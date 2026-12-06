# Configuration Drift Report: Star Insurance Co. (Simulated)

- Baseline settings checked: 15
- Drifted settings: 7

| Setting | Drift | Expected | Actual | Controls |
| --- | --- | --- | --- | --- |
| authentication.mfa_required_all_users | Changed | True | False | CM-6, IA-2 |
| endpoint.disk_encryption | Missing | AES-256 | (not present) | CM-6, SC-28 |
| logging.log_retention_days | Changed | 365 | 90 | CM-6, AU-11, AU-12 |
| network.min_tls_version | Changed | 1.2 | 1.0 | CM-6, SC-8 |
| network.rdp_enabled | Changed | False | True | CM-6, CM-7 |
| password_policy.min_length | Changed | 14 | 8 | CM-6, IA-5 |
| network.ftp_enabled | Unexpected | (not in baseline) | True | CM-6, CM-7 |
