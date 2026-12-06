# Capstone: Security Assessment and Improvement Plan

**Scenario (simulated):** Star Insurance Company, a regional insurer with about 150 employees, 156 systems in scope, and sensitive policyholder data (PII, PHI, financial). Regulated under the National Association of Insurance Commissioners (NAIC) Insurance Data Security Model Law (#668).

## Approach

1. **Discover.** Authenticated and unauthenticated scans with Tenable Nessus and OpenVAS, Nmap discovery, Burp Suite web testing, CIS-CAT configuration audits, plus stakeholder interviews and a policy review.
2. **Validate.** Critical findings verified with Metasploit following National Institute of Standards and Technology (NIST) Special Publication (SP) 800-115 and Penetration Testing Execution Standard (PTES).
3. **Analyze.** Findings scored with Common Vulnerability Scoring System (CVSS) v3.1 and entered in a risk register (likelihood x impact). Controls mapped to NIST Cybersecurity Framework (CSF) and the NAIC Model Law in RSA Archer.
4. **Remediate.** Four-phase roadmap, five policies, zero trust Identity and Access Management (IAM), Endpoint Detection and Response (EDR), Security Information and Event Management (SIEM), and a phased Amazon Web Services (AWS) migration.

## Key baseline findings

| Area | Finding |
| --- | --- |
| Vulnerabilities | 1,247 findings: 43 Critical, 87 High, 512 Medium, 605 Low |
| Legacy systems | 12 Windows Server 2008 R2 and 8 CentOS 6 servers, all end-of-life |
| Exposure | 847 open ports across 23 exposed services |
| Patching | 187-day average to remediate Critical vulnerabilities |
| Authentication | 15% of remote access users had Multi-Factor Authentication (MFA) |
| Third parties | 83 vendors (37 critical); none assessed; no contract security clauses |
| Governance | 37% of 47 NAIC requirements documented; no data classification or vendor risk policy; incident response plan last updated 2019 |
| People | 23% phishing simulation click rate |

## Artifacts

- [`risk_register.csv`](risk_register.csv): 11 prioritized risks with evidence, likelihood, impact, NIST 800-53 controls, treatment, and owner.
- [`policies/`](policies): summaries of the five policies adopted: SEC-001 Access Control, SEC-002 Incident Response, SEC-003 Patch Management, SEC-004 Vendor Risk Management, SEC-005 Data Classification.

## Risk scoring

Risk score = Likelihood (1-5) x Impact (1-5). Ratings: Critical 20-25, High 12-19, Medium 6-11, Low 1-5. Individual vulnerability severity uses the CVSS v3.1 bands (Critical 9.0-10.0, High 7.0-8.9, Medium 4.0-6.9, Low 0.1-3.9).

Scores in the register summarize the assessment evidence and are illustrative for this simulated environment.
