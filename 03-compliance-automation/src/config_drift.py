#!/usr/bin/env python3
"""config_drift.py - Compare a system's current settings to an approved baseline.

Flags missing, changed and unexpected settings, maps each to NIST SP 800-53 CM-6
(Configuration Settings) plus a more specific control where one applies, and writes a
markdown drift report. Exit code is 1 when drift is found, so it can gate a pipeline.

Standard library only. Python 3.9+.

Example:
  python src/config_drift.py --baseline sample_data/baseline_config.json \
      --current sample_data/current_config.json --out output/config_drift_report.md
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

# Setting-name keyword -> extra control beyond CM-6.
CONTROL_HINTS = {
    "password": "IA-5", "mfa": "IA-2", "lockout": "AC-7", "tls": "SC-8",
    "encrypt": "SC-28", "rdp": "CM-7", "telnet": "CM-7", "smbv1": "CM-7",
    "firewall": "SC-7", "audit": "AU-2", "logging": "AU-12", "session": "AC-12",
    "admin": "AC-6", "patch": "SI-2", "antivirus": "SI-3", "edr": "SI-3",
    "ftp": "CM-7", "retention": "AU-11",
}


def flatten(data: Dict[str, Any], prefix: str = "") -> Dict[str, Any]:
    """Flatten nested dicts to dotted keys: {"a": {"b": 1}} -> {"a.b": 1}."""
    flat: Dict[str, Any] = {}
    for key, value in data.items():
        full = f"{prefix}.{key}" if prefix else key
        if isinstance(value, dict):
            flat.update(flatten(value, full))
        else:
            flat[full] = value
    return flat


def controls_for(setting: str) -> str:
    extras = sorted({c for hint, c in CONTROL_HINTS.items() if hint in setting.lower()})
    return ", ".join(["CM-6"] + extras)


def compare(baseline: Dict[str, Any], current: Dict[str, Any]) -> List[Dict[str, str]]:
    base, cur = flatten(baseline), flatten(current)
    drift: List[Dict[str, str]] = []
    for key in sorted(base):
        if key not in cur:
            drift.append({"setting": key, "type": "Missing", "expected": str(base[key]),
                          "actual": "(not present)", "controls": controls_for(key)})
        elif cur[key] != base[key]:
            drift.append({"setting": key, "type": "Changed", "expected": str(base[key]),
                          "actual": str(cur[key]), "controls": controls_for(key)})
    for key in sorted(set(cur) - set(base)):
        drift.append({"setting": key, "type": "Unexpected", "expected": "(not in baseline)",
                      "actual": str(cur[key]), "controls": controls_for(key)})
    return drift


def render(drift: List[Dict[str, str]], total: int, system: str) -> str:
    lines = [f"# Configuration Drift Report: {system}", "",
             f"- Baseline settings checked: {total}",
             f"- Drifted settings: {len(drift)}", ""]
    if not drift:
        lines.append("No drift detected. Current configuration matches the baseline.")
    else:
        lines += ["| Setting | Drift | Expected | Actual | Controls |",
                  "| --- | --- | --- | --- | --- |"]
        for d in drift:
            lines.append(f"| {d['setting']} | {d['type']} | {d['expected']} | "
                         f"{d['actual']} | {d['controls']} |")
    lines.append("")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(description="Detect configuration drift against a baseline.")
    p.add_argument("--baseline", type=Path, required=True)
    p.add_argument("--current", type=Path, required=True)
    p.add_argument("--system", default="System")
    p.add_argument("--out", type=Path, default=Path("output/config_drift_report.md"))
    args = p.parse_args(argv)

    baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
    current = json.loads(args.current.read_text(encoding="utf-8"))
    drift = compare(baseline, current)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(render(drift, len(flatten(baseline)), args.system), encoding="utf-8")
    print(f"{len(drift)} drifted setting(s). Report: {args.out}")
    return 1 if drift else 0


if __name__ == "__main__":
    sys.exit(main())
