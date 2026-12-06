import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import config_drift  # noqa: E402
import vuln_to_poam as v  # noqa: E402

SAMPLE = ROOT / "sample_data"


def finding(**kw):
    base = dict(source="Nessus", host="10.0.0.1", port="443", protocol="tcp",
                name="Test", description="", solution="", cvss=None, scanner_risk="")
    base.update(kw)
    return v.Finding(**base)


class SeverityTests(unittest.TestCase):
    def test_cvss_v31_bands(self):
        cases = {10.0: "Critical", 9.0: "Critical", 8.9: "High", 7.0: "High",
                 6.9: "Medium", 4.0: "Medium", 3.9: "Low", 0.1: "Low", 0.0: None}
        for score, expected in cases.items():
            self.assertEqual(v.severity_from_cvss(score), expected, score)

    def test_falls_back_to_scanner_label_without_cvss(self):
        self.assertEqual(v.classify(finding(scanner_risk="High")), "High")
        self.assertIsNone(v.classify(finding(scanner_risk="None")))


class ControlMappingTests(unittest.TestCase):
    def test_always_includes_ra5(self):
        controls, _ = v.map_controls(finding(name="Something odd"))
        self.assertIn("RA-5", controls)
        self.assertIn("SI-2", controls)  # default when nothing specific matches

    def test_unsupported_os(self):
        controls, _ = v.map_controls(finding(name="Unsupported Windows OS"))
        self.assertIn("SA-22", controls)

    def test_cleartext_protocol(self):
        controls, _ = v.map_controls(finding(name="Unencrypted Telnet Server"))
        self.assertIn("SC-8", controls)

    def test_default_password(self):
        controls, _ = v.map_controls(finding(name="FTP Server Default Password"))
        self.assertIn("IA-5", controls)


class PoamBuildTests(unittest.TestCase):
    def build(self, findings, scan=date(2026, 3, 2), as_of=date(2026, 3, 20)):
        return v.build_poam(findings, scan, as_of, "Test System")

    def test_due_date_uses_sla(self):
        rows, _ = self.build([finding(cvss=9.8, cves=["CVE-2019-0708"])])
        self.assertEqual(rows[0]["Severity"], "Critical")
        self.assertEqual(rows[0]["Scheduled Completion Date"], "2026-03-09")

    def test_overdue_status(self):
        rows, _ = self.build([finding(cvss=9.8)])
        self.assertEqual(rows[0]["Status"], "Overdue")
        self.assertEqual(rows[0]["Days Overdue"], "11")
        rows, _ = self.build([finding(cvss=5.0)])
        self.assertEqual(rows[0]["Status"], "Open")

    def test_same_cve_merges_across_scanners_and_hosts(self):
        a = finding(host="10.0.0.1", cvss=8.1, cves=["CVE-2017-0143"], source="Nessus")
        b = finding(host="10.0.0.2", cvss=8.1, cves=["CVE-2017-0143"], source="OpenVAS", name="EternalBlue")
        rows, _ = self.build([a, b])
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["Asset Count"], "2")
        self.assertEqual(rows[0]["Source Scanner(s)"], "Nessus, OpenVAS")

    def test_informational_skipped_and_counted(self):
        rows, stats = self.build([finding(cvss=0.0), finding(cvss=7.5, name="Real")])
        self.assertEqual(len(rows), 1)
        self.assertEqual(stats["informational_skipped"], 1)

    def test_sorted_worst_first_and_ids_sequential(self):
        rows, _ = self.build([finding(name="low", cvss=2.0), finding(name="crit", cvss=9.9)])
        self.assertEqual([r["Severity"] for r in rows], ["Critical", "Low"])
        self.assertTrue(rows[0]["POAM ID"].endswith("0001"))


class EndToEndTests(unittest.TestCase):
    def test_sample_files_produce_expected_counts(self):
        findings = v.parse_nessus(SAMPLE / "nessus_sample.csv") + \
            v.parse_openvas(SAMPLE / "openvas_sample.csv")
        rows, stats = v.build_poam(findings, date(2026, 3, 2), date(2026, 3, 20), "Sample")
        self.assertEqual(stats["raw_findings"], 29)
        self.assertEqual(len(rows), 15)

    def test_cli_writes_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            code = v.main(["--nessus", str(SAMPLE / "nessus_sample.csv"),
                           "--scan-date", "2026-03-02", "--out", tmp])
            self.assertEqual(code, 0)
            for name in ("poam.csv", "compliance_summary.md", "findings_normalized.json"):
                self.assertTrue((Path(tmp) / name).exists(), name)

    def test_missing_file_returns_error_code(self):
        self.assertEqual(v.main(["--nessus", "does_not_exist.csv"]), 2)


class ConfigDriftTests(unittest.TestCase):
    def test_detects_changed_missing_unexpected(self):
        base = {"a": {"x": 1, "y": 2}, "mfa": True}
        cur = {"a": {"x": 9}, "mfa": True, "ftp_enabled": True}
        drift = {d["setting"]: d["type"] for d in config_drift.compare(base, cur)}
        self.assertEqual(drift, {"a.x": "Changed", "a.y": "Missing", "ftp_enabled": "Unexpected"})

    def test_no_drift_when_identical(self):
        self.assertEqual(config_drift.compare({"a": 1}, {"a": 1}), [])

    def test_control_hints(self):
        self.assertIn("IA-5", config_drift.controls_for("password_policy.min_length"))


if __name__ == "__main__":
    unittest.main()
