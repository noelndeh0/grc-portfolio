# Policy Summaries (Simulated Organization)

Summaries of the five policies produced in the capstone. Each addresses a root cause found in the assessment and maps to National Institute of Standards and Technology (NIST) Special Publication (SP) 800-53 Rev. 5.

| Identifier (ID) | Policy | Key requirements | Primary controls |
| --- | --- | --- | --- |
| SEC-001 | Access Control | Role-based access with least privilege; universal Multi-Factor Authentication (MFA) on all access methods; separate admin accounts; just-in-time privileged access; quarterly recertification; passwords per NIST SP 800-63B (14+ characters, no forced complexity or periodic rotation, breached-password screening) | AC-2, AC-6, IA-2, IA-5 |
| SEC-002 | Incident Response | Lifecycle per NIST SP 800-61 Rev. 2; Computer Security Incident Response Team (Commander, Technical Lead, Communications Lead, Legal Liaison); 72-hour regulatory notification; quarterly tabletop exercises | IR-1, IR-4, IR-8 |
| SEC-003 | Patch Management | Weekly vulnerability scanning; remediation Service Level Agreements (SLAs) by Common Vulnerability Scoring System (CVSS) v3.1 severity: Critical 7 days, High 30 days, Medium 90 days | RA-5, SI-2 |
| SEC-004 | Vendor Risk Management | Tiered vendor assessments; annual comprehensive review of critical vendors (SOC 2 Type II, pen test results); security clauses in all contracts including right to audit and 24-hour breach notification | SA-9, SR-3, SR-6 |
| SEC-005 | Data Classification | Four classification tiers with handling rules; AES-256 at rest, Transport Layer Security (TLS) 1.3 in transit; access based on tier | RA-2, SC-12, SC-28 |
