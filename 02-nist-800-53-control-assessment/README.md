# NIST SP 800-53 Control Assessment and PCI DSS Policy

**Scenario (simulated):** Fielder Medical Center (FMC), a medical center that must comply with FISMA and plans a new point-of-sale system for medical equipment sales. A (simulated) Security Assessment Report identified deficiencies across governance, technical controls, and operations.

## Control gaps assessed

| Control | Name | Risk | Why remediation, not acceptance |
| --- | --- | --- | --- |
| AC-6 | Least Privilege | High | Compromised accounts could expose doctors' PII; conflicts with FISMA and the Privacy Act |
| CA-5 | Plan of Action and Milestones | Moderate | OMB M-14-03 expects agencies to manage weaknesses with POA&Ms; absence threatens the ATO |
| CA-7 | Continuous Monitoring | High | Without monitoring, incidents and configuration drift go undetected (NIST SP 800-137) |
| RA-3 | Risk Assessment | High | Assessment predates the new credentialing system; FISMA requires periodic risk assessment |
| RA-7 | Risk Response | Moderate | Undocumented risk decisions undermine RMF governance (NIST SP 800-39) |

## Artifacts

- [`poam.csv`](poam.csv): Plan of Action and Milestones with actions, resources, responsible roles, and milestones (days relative to kickoff).
- [`pci-dss-policy.md`](pci-dss-policy.md): PCI DSS policy covering POS security, firewalls and passwords, MFA, and PII protection.

## References

- NIST SP 800-53 Rev. 5, Security and Privacy Controls for Information Systems and Organizations
- NIST SP 800-39, Managing Information Security Risk
- NIST SP 800-137, Information Security Continuous Monitoring
- OMB Memorandum M-14-03
