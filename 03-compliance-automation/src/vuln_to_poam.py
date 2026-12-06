#!/usr/bin/env python3
"""vuln_to_poam.py - Turn vulnerability scan exports into a POA&M and compliance summary.

Reads Tenable Nessus and/or OpenVAS CSV exports, normalizes and de-duplicates the
findings, maps each one to NIST SP 800-53 Rev. 5 controls, assigns a CVSS v3.1
severity and a remediation due date, then writes:

  poam.csv                 Plan of Action & Milestones (one row per unique weakness)
  poam.xlsx                Same data, formatted (only if openpyxl is installed)
  findings_normalized.json Every normalized finding, for audit traceability
  compliance_summary.md    Severity, control-family and SLA rollup for reviewers

Standard library only (openpyxl optional). Python 3.9+.

Example:
  python src/vuln_to_poam.py \
      --nessus sample_data/nessus_sample.csv \
      --openvas sample_data/openvas_sample.csv \
      --system "Star Insurance Co. (Simulated)" \
      --scan-date 2026-03-02 --as-of 2026-03-20 --out output
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, field
from datetime import date, timedelta
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

# ---------------------------------------------------------------------------
# Policy constants
# ---------------------------------------------------------------------------

# Remediation SLAs in days. Critical/High/Medium follow the 7/30/90 timelines in the
# capstone Patch Management Policy (SEC-003); Low is set to 180 days.
SLA_DAYS: Dict[str, int] = {"Critical": 7, "High": 30, "Medium": 90, "Low": 180}
SEVERITY_ORDER = ["Critical", "High", "Medium", "Low"]

# Scanner risk labels, used only when a finding has no CVSS score.
RISK_LABEL_TO_SEVERITY = {
    "critical": "Critical",
    "high": "High",
    "medium": "Medium",
    "moderate": "Medium",
    "low": "Low",
}

# Ordered (regex, controls, reason) rules. Every finding also gets RA-5
# (Vulnerability Monitoring and Scanning) because a scan produced it.
CONTROL_RULES: List[Tuple[re.Pattern, List[str], str]] = [
    (re.compile(r"unsupported|end[- ]of[- ]life|\beol\b|no longer supported", re.I),
     ["SA-22", "SI-2"], "Unsupported system component"),
    (re.compile(r"security update|patch|ms\d{2}-\d{3}|\bkb\d{6,}|remote code execution|"
                r"privilege escalation|buffer overflow|use[- ]after[- ]free", re.I),
     ["SI-2"], "Missing patch / flaw remediation"),
    (re.compile(r"default (password|credential|account)|weak password|blank password|"
                r"password never expires|no password", re.I),
     ["IA-5", "AC-2"], "Authenticator / account management"),
    (re.compile(r"telnet|\bftp\b|cleartext|clear[- ]text|unencrypted|plaintext|"
                r"\bssl\b|\btls\b|cipher|certificate|smb signing|weak encryption", re.I),
     ["SC-8", "SC-13"], "Transmission confidentiality / cryptography"),
    (re.compile(r"\brdp\b|remote desktop|smbv1|smb version 1|open port|unnecessary service|"
                r"exposed service|snmp|nfs|rpc|vnc", re.I),
     ["CM-7", "SC-7"], "Least functionality / boundary protection"),
    (re.compile(r"misconfig|hardening|benchmark|cis[- ]|baseline|guest account|"
                r"directory listing|insecure configuration", re.I),
     ["CM-6"], "Configuration settings"),
    (re.compile(r"privilege|administrator access|world[- ]writable|excessive permission", re.I),
     ["AC-6"], "Least privilege"),
    (re.compile(r"logging disabled|audit (policy|log)|no logging", re.I),
     ["AU-2", "AU-12"], "Audit and logging"),
]

MILESTONE_TEMPLATE = (
    "1) Validate finding and assign system owner by {m1}; "
    "2) Apply patch, configuration change, or documented compensating control by {m2}; "
    "3) Rescan to verify closure and update POA&M by {due}"
)

POAM_COLUMNS = [
    "POAM ID", "Weakness Name", "Weakness Description", "Source Scanner(s)",
    "Affected Assets", "Asset Count", "NIST 800-53 Controls", "Control Mapping Basis",
    "CVE(s)", "CVSS v3.1 Score", "Severity", "Detection Date",
    "Scheduled Completion Date", "SLA (days)", "Milestones",
    "Recommended Remediation", "Resources Required", "Point of Contact",
    "Status", "Days Overdue",
]


# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------

@dataclass
class Finding:
    source: str
    host: str
    port: str
    protocol: str
    name: str
    description: str
    solution: str
    cvss: Optional[float]
    scanner_risk: str
    cves: List[str] = field(default_factory=list)
    plugin_id: str = ""

    @property
    def asset(self) -> str:
        return f"{self.host}:{self.port}" if self.port not in ("", "0") else self.host


# ---------------------------------------------------------------------------
# Parsing
# ---------------------------------------------------------------------------

CVE_RE = re.compile(r"CVE-\d{4}-\d{4,7}", re.I)


def _norm_header(h: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (h or "").lower())


def _pick(row: Dict[str, str], *aliases: str) -> str:
    """Return the first non-empty value among header aliases (case/punctuation blind)."""
    lookup = {_norm_header(k): v for k, v in row.items() if k}
    for alias in aliases:
        val = lookup.get(_norm_header(alias))
        if val is not None and str(val).strip() != "":
            return str(val).strip()
    return ""


def _to_float(value: str) -> Optional[float]:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _extract_cves(*values: str) -> List[str]:
    found = set()
    for v in values:
        found.update(m.upper() for m in CVE_RE.findall(v or ""))
    return sorted(found)


def parse_nessus(path: Path) -> List[Finding]:
    """Parse a Tenable Nessus CSV export."""
    findings: List[Finding] = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            name = _pick(row, "Name")
            host = _pick(row, "Host")
            if not name or not host:
                continue
            cvss = _to_float(_pick(row, "CVSS v3.0 Base Score", "CVSS v3.1 Base Score",
                                   "CVSS v3 Base Score"))
            if cvss is None:  # fall back to CVSS v2 only when no v3 score exists
                cvss = _to_float(_pick(row, "CVSS v2.0 Base Score", "CVSS"))
            findings.append(Finding(
                source="Nessus",
                host=host,
                port=_pick(row, "Port") or "0",
                protocol=_pick(row, "Protocol"),
                name=name,
                description=_pick(row, "Description", "Synopsis"),
                solution=_pick(row, "Solution"),
                cvss=cvss,
                scanner_risk=_pick(row, "Risk"),
                cves=_extract_cves(_pick(row, "CVE"), _pick(row, "Description")),
                plugin_id=_pick(row, "Plugin ID"),
            ))
    return findings


def parse_openvas(path: Path) -> List[Finding]:
    """Parse an OpenVAS / Greenbone CSV report."""
    findings: List[Finding] = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            name = _pick(row, "NVT Name", "Name")
            host = _pick(row, "IP", "Host")
            if not name or not host:
                continue
            findings.append(Finding(
                source="OpenVAS",
                host=host,
                port=_pick(row, "Port") or "0",
                protocol=_pick(row, "Port Protocol", "Protocol"),
                name=name,
                description=_pick(row, "Summary", "Specific Result"),
                solution=_pick(row, "Solution"),
                cvss=_to_float(_pick(row, "CVSS")),
                scanner_risk=_pick(row, "Severity"),
                cves=_extract_cves(_pick(row, "CVEs"), _pick(row, "Summary")),
                plugin_id=_pick(row, "NVT OID"),
            ))
    return findings


# ---------------------------------------------------------------------------
# Scoring and mapping
# ---------------------------------------------------------------------------

def severity_from_cvss(score: float) -> Optional[str]:
    """CVSS v3.1 qualitative bands (FIRST): 0.0 None, 0.1-3.9 Low, 4.0-6.9 Medium,
    7.0-8.9 High, 9.0-10.0 Critical. Returns None for 0.0 (informational)."""
    if score >= 9.0:
        return "Critical"
    if score >= 7.0:
        return "High"
    if score >= 4.0:
        return "Medium"
    if score > 0.0:
        return "Low"
    return None


def classify(finding: Finding) -> Optional[str]:
    """Severity from CVSS when present, else from the scanner's own risk label."""
    if finding.cvss is not None:
        return severity_from_cvss(finding.cvss)
    return RISK_LABEL_TO_SEVERITY.get(finding.scanner_risk.strip().lower())


def map_controls(finding: Finding) -> Tuple[List[str], List[str]]:
    """Return (sorted control IDs, human-readable mapping reasons)."""
    text = " ".join([finding.name, finding.description, finding.solution])
    controls = {"RA-5"}
    reasons = ["Identified by vulnerability scan (RA-5)"]
    for pattern, ctrls, reason in CONTROL_RULES:
        if pattern.search(text):
            controls.update(ctrls)
            reasons.append(reason)
    if len(controls) == 1:  # nothing specific matched: assume a flaw needing remediation
        controls.add("SI-2")
        reasons.append("Default: flaw remediation")
    return sorted(controls), reasons


# ---------------------------------------------------------------------------
# POA&M construction
# ---------------------------------------------------------------------------

def group_key(f: Finding) -> str:
    """Group the same weakness across hosts and scanners.
    A finding with CVEs groups on its lowest CVE ID, otherwise on its normalized name."""
    if f.cves:
        return f"cve:{f.cves[0]}"
    return "name:" + re.sub(r"\s+", " ", f.name.strip().lower())


def build_poam(findings: Iterable[Finding], scan_date: date, as_of: date,
               system: str) -> Tuple[List[Dict[str, str]], Dict[str, int]]:
    groups: Dict[str, List[Finding]] = defaultdict(list)
    stats = {"raw_findings": 0, "informational_skipped": 0}
    for f in findings:
        stats["raw_findings"] += 1
        if classify(f) is None:
            stats["informational_skipped"] += 1
            continue
        groups[group_key(f)].append(f)

    rows: List[Dict[str, str]] = []
    for members in groups.values():
        # Worst-case representative drives severity, text and score.
        rep = max(members, key=lambda m: (m.cvss if m.cvss is not None else -1.0))
        severity = classify(rep) or "Low"
        sla = SLA_DAYS[severity]
        due = scan_date + timedelta(days=sla)
        controls, reasons = map_controls(rep)
        cves = sorted({c for m in members for c in m.cves})
        assets = sorted({m.asset for m in members})
        sources = sorted({m.source for m in members})
        overdue = max((as_of - due).days, 0)
        rows.append({
            "POAM ID": "",  # assigned after sorting
            "Weakness Name": rep.name,
            "Weakness Description": rep.description,
            "Source Scanner(s)": ", ".join(sources),
            "Affected Assets": "; ".join(assets),
            "Asset Count": str(len(assets)),
            "NIST 800-53 Controls": ", ".join(controls),
            "Control Mapping Basis": "; ".join(reasons),
            "CVE(s)": ", ".join(cves),
            "CVSS v3.1 Score": f"{rep.cvss:.1f}" if rep.cvss is not None else "",
            "Severity": severity,
            "Detection Date": scan_date.isoformat(),
            "Scheduled Completion Date": due.isoformat(),
            "SLA (days)": str(sla),
            "Milestones": MILESTONE_TEMPLATE.format(
                m1=(scan_date + timedelta(days=min(2, sla))).isoformat(),
                m2=(scan_date + timedelta(days=max(sla - 2, 1))).isoformat(),
                due=due.isoformat()),
            "Recommended Remediation": rep.solution or "Review vendor guidance.",
            "Resources Required": "TBD (system owner / IT operations)",
            "Point of Contact": "TBD",
            "Status": "Overdue" if overdue else "Open",
            "Days Overdue": str(overdue),
        })

    rows.sort(key=lambda r: (SEVERITY_ORDER.index(r["Severity"]),
                             -float(r["CVSS v3.1 Score"] or 0), r["Weakness Name"]))
    prefix = re.sub(r"[^A-Z0-9]", "", system.upper())[:6] or "SYS"
    for i, row in enumerate(rows, start=1):
        row["POAM ID"] = f"{prefix}-POAM-{i:04d}"
    return rows, stats


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def write_csv(rows: List[Dict[str, str]], path: Path) -> None:
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=POAM_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def write_xlsx(rows: List[Dict[str, str]], path: Path) -> bool:
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Alignment, Font, PatternFill
        from openpyxl.utils import get_column_letter
    except ImportError:
        return False
    wb = Workbook()
    ws = wb.active
    ws.title = "POA&M"
    ws.append(POAM_COLUMNS)
    for row in rows:
        ws.append([row[c] for c in POAM_COLUMNS])
    header_fill = PatternFill("solid", fgColor="1F3864")
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = header_fill
        cell.alignment = Alignment(wrap_text=True, vertical="center")
    sev_fill = {"Critical": "F4B6B6", "High": "F8CBAD", "Medium": "FFE699", "Low": "C6E0B4"}
    sev_col = POAM_COLUMNS.index("Severity") + 1
    wide = {"Weakness Description", "Affected Assets", "Milestones",
            "Recommended Remediation", "Control Mapping Basis"}
    for idx, col in enumerate(POAM_COLUMNS, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = 48 if col in wide else 20
    for r in range(2, ws.max_row + 1):
        for c in range(1, len(POAM_COLUMNS) + 1):
            ws.cell(r, c).alignment = Alignment(wrap_text=True, vertical="top")
        sev = ws.cell(r, sev_col).value
        if sev in sev_fill:
            ws.cell(r, sev_col).fill = PatternFill("solid", fgColor=sev_fill[sev])
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = ws.dimensions
    wb.save(path)
    return True


def write_summary(rows: List[Dict[str, str]], stats: Dict[str, int], system: str,
                  scan_date: date, as_of: date, path: Path) -> None:
    sev = Counter(r["Severity"] for r in rows)
    assets = {a for r in rows for a in r["Affected Assets"].split("; ") if a}
    hosts = {a.split(":")[0] for a in assets}
    families: Counter = Counter()
    for r in rows:
        for c in r["NIST 800-53 Controls"].split(", "):
            families[c] += 1
    overdue = [r for r in rows if r["Status"] == "Overdue"]

    lines = [
        f"# Vulnerability Compliance Summary: {system}",
        "",
        f"- Scan date: {scan_date.isoformat()}",
        f"- Report as-of date: {as_of.isoformat()}",
        f"- Raw scanner findings: {stats['raw_findings']} "
        f"({stats['informational_skipped']} informational skipped)",
        f"- Unique weaknesses (POA&M items): {len(rows)}",
        f"- Affected hosts: {len(hosts)}",
        "",
        "## Weaknesses by severity (CVSS v3.1 bands)",
        "",
        "| Severity | Count | SLA (days) | Overdue as of report date |",
        "| --- | ---: | ---: | ---: |",
    ]
    for s in SEVERITY_ORDER:
        o = sum(1 for r in overdue if r["Severity"] == s)
        lines.append(f"| {s} | {sev.get(s, 0)} | {SLA_DAYS[s]} | {o} |")
    lines += ["", "## NIST SP 800-53 controls implicated", "",
              "| Control | POA&M items |", "| --- | ---: |"]
    for ctrl, n in sorted(families.items(), key=lambda kv: (-kv[1], kv[0])):
        lines.append(f"| {ctrl} | {n} |")
    lines += ["", "## Top 10 by CVSS", "",
              "| POAM ID | Severity | CVSS | Weakness | Assets | Due |",
              "| --- | --- | ---: | --- | ---: | --- |"]
    top = sorted(rows, key=lambda r: -float(r["CVSS v3.1 Score"] or 0))[:10]
    for r in top:
        lines.append(f"| {r['POAM ID']} | {r['Severity']} | {r['CVSS v3.1 Score']} | "
                     f"{r['Weakness Name']} | {r['Asset Count']} | {r['Scheduled Completion Date']} |")
    lines += ["", "_Generated by vuln_to_poam.py. Control mappings are rule-based starting points "
              "and must be reviewed by the system owner or assessor._", ""]
    path.write_text("\n".join(lines), encoding="utf-8")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Convert vulnerability scans into a POA&M.")
    p.add_argument("--nessus", type=Path, help="Nessus CSV export")
    p.add_argument("--openvas", type=Path, help="OpenVAS CSV report")
    p.add_argument("--system", default="System", help="System name used in report titles and IDs")
    p.add_argument("--scan-date", type=date.fromisoformat, default=date.today(),
                   help="Detection date, YYYY-MM-DD (default: today)")
    p.add_argument("--as-of", type=date.fromisoformat, default=None,
                   help="Date used to compute overdue items (default: scan date)")
    p.add_argument("--out", type=Path, default=Path("output"), help="Output directory")
    args = p.parse_args(argv)
    if not (args.nessus or args.openvas):
        p.error("provide at least one of --nessus or --openvas")
    args.as_of = args.as_of or args.scan_date
    return args


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)
    findings: List[Finding] = []
    for path, parser in ((args.nessus, parse_nessus), (args.openvas, parse_openvas)):
        if path:
            if not path.exists():
                print(f"error: file not found: {path}", file=sys.stderr)
                return 2
            findings.extend(parser(path))

    rows, stats = build_poam(findings, args.scan_date, args.as_of, args.system)
    args.out.mkdir(parents=True, exist_ok=True)
    write_csv(rows, args.out / "poam.csv")
    wrote_xlsx = write_xlsx(rows, args.out / "poam.xlsx")
    (args.out / "findings_normalized.json").write_text(
        json.dumps([asdict(f) for f in findings], indent=2), encoding="utf-8")
    write_summary(rows, stats, args.system, args.scan_date, args.as_of,
                  args.out / "compliance_summary.md")

    print(f"{stats['raw_findings']} raw findings -> {len(rows)} POA&M items "
          f"({stats['informational_skipped']} informational skipped)")
    print(f"Wrote outputs to {args.out}/ "
          f"(poam.csv{', poam.xlsx' if wrote_xlsx else ''}, compliance_summary.md, "
          f"findings_normalized.json)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
