# Compliance Automation (Python)

Two standard-library tools that automate routine Governance, Risk, and Compliance (GRC) evidence work.

## 1. `vuln_to_poam.py`: scan results to POA&M

Converts Nessus and OpenVAS Comma-Separated Values (CSV) exports into a Plan of Action and Milestones.

**What it does**
- Parses and normalizes both scanner formats; tolerates header variations.
- Groups the same weakness across hosts and scanners (by CVE, else by name) into one POA&M item with an asset list.
- Assigns Common Vulnerability Scoring System (CVSS) v3.1 severity bands (Critical 9.0-10.0, High 7.0-8.9, Medium 4.0-6.9, Low 0.1-3.9); skips informational results.
- Maps each weakness to National Institute of Standards and Technology (NIST) Special Publication (SP) 800-53 Rev. 5 controls (always RA-5; plus SI-2, SA-22, IA-5, SC-8, CM-6, CM-7, and others by rule) and records the basis for the mapping.
- Sets due dates from remediation Service Level Agreements (SLAs) (Critical 7, High 30, Medium 90, Low 180 days) and flags overdue items against an as-of date.
- Writes `poam.csv`, `poam.xlsx` (if `openpyxl` is installed), `compliance_summary.md`, and `findings_normalized.json`.

```bash
python3 src/vuln_to_poam.py \
  --nessus sample_data/nessus_sample.csv \
  --openvas sample_data/openvas_sample.csv \
  --system "Star Insurance Co. (Simulated)" \
  --scan-date 2026-03-02 --as-of 2026-03-20 --out output
```

Sample result: 29 raw findings become 15 POA&M items (4 Critical, 3 High, 6 Medium, 2 Low); all 4 Critical items are overdue as of 2026-03-20. See [`output/compliance_summary.md`](output/compliance_summary.md).

## 2. `config_drift.py`: baseline vs. current configuration

Compares a JavaScript Object Notation (JSON) baseline to current settings and reports missing, changed, and unexpected settings mapped to CM-6 plus a related control (IA-5, IA-2, SC-8, CM-7, AU-11, and others). Returns exit code 1 when drift is found, so it can fail a pipeline.

```bash
python3 src/config_drift.py \
  --baseline sample_data/baseline_config.json \
  --current sample_data/current_config.json \
  --system "Star Insurance Co. (Simulated)"
```

Sample result: 7 drifted settings, including Multi-Factor Authentication (MFA) disabled, Transport Layer Security (TLS) 1.0 allowed, and an 8-character minimum password length against a 14-character baseline. See [`output/config_drift_report.md`](output/config_drift_report.md).

## Tests

```bash
python3 -m unittest discover -s tests -v
```

17 tests cover severity bands, control mapping, SLA and overdue logic, cross-scanner de-duplication, Command-Line Interface (CLI) behavior, and drift detection.

## Notes and limits

- **Sample data is synthetic.** `sample_data/make_sample_data.py` regenerates it; plugin IDs are illustrative.
- Control mappings are keyword rules meant as a first pass. An assessor or system owner must review them.
- Findings with several Common Vulnerabilities and Exposures (CVEs) group under their lowest CVE Identifier (ID).
- POA&M owner, resources, and point of contact are left as `TBD` for the system owner to fill in.
