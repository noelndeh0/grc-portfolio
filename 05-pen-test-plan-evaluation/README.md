# Penetration Test Plan Evaluation

**Scenario (simulated):** Western View Hospital engaged a consultancy for internal and external network testing plus phone-based social engineering. Goal: protect reputation and continuity, test control effectiveness, and avoid Health Insurance Portability and Accountability Act (HIPAA) violations.

**Standards used:** National Institute of Standards and Technology (NIST) Special Publication (SP) 800-115, Penetration Testing Execution Standard (PTES), HIPAA Security Rule, Payment Card Industry Data Security Standard (PCI DSS)

## Misalignments found

| Area | Issue in the plan | Risk |
| --- | --- | --- |
| Objectives | Tester would use directory traversal to find private patient data | Accessing ePHI without documented authorization can itself violate HIPAA ("minimum necessary") |
| Methodology | Activities listed without a phased approach (planning, discovery, attack, reporting) | No client authorization point before sensitive actions |
| Governance | No Rules of Engagement: Internet Protocol (IP) ranges, timing, and ePHI handling undefined | Scope creep and legal exposure |
| Processes | Incident response process not integrated or tested | Operational disruption; missed chance to test detection |
| Ethics | Social engineering script name-drops real security staff | Erodes trust and verification practices |
| Compliance | No PCI DSS scoping despite payment data | Cardholder data environment segmentation untested |

## Recommendations
1. **Signed Rules of Engagement** covering scope, timing, authorized techniques, and data handling. Testers may prove access to ePHI (for example, "read access to the Patient Records share") but must not open, copy, or exfiltrate it.
2. **Refocused post-exploitation** that maps attack paths to critical assets without touching live ePHI.
3. **Revised social engineering** script that directs the employee to verify through the official help desk number, testing policy adherence without using real staff names.
4. **Add PCI DSS scope**, including segmentation testing of the cardholder data environment.
5. **Coordinate with the IR team** so the test also exercises detection and response.
