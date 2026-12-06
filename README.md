# GRC Portfolio: Noel Ndeh

Governance, Risk, and Compliance (GRC) work products built during my M.S. in Cybersecurity and Information Assurance (Western Governors University, 2026). U.S. Air Force veteran, active Secret clearance, CompTIA Security+, CySA+, PenTest+, Network+.

> **All organizations, systems, hosts, and data in this repository are simulated** for academic and demonstration purposes. Nothing here comes from a real employer or a real environment.

## What's inside

| Folder | Artifact | Frameworks and skills shown |
| --- | --- | --- |
| [01-capstone-security-assessment](01-capstone-security-assessment) | Security assessment, risk register, and five policies for a simulated insurer | National Institute of Standards and Technology (NIST) Cybersecurity Framework (CSF), National Association of Insurance Commissioners (NAIC) Model Law, Center for Internet Security (CIS) Controls, Common Vulnerability Scoring System (CVSS) v3.1, Third-Party Risk Management (TPRM), RSA Archer |
| [02-nist-800-53-control-assessment](02-nist-800-53-control-assessment) | Control gap assessment, Plan of Action and Milestones (POA&M), and Payment Card Industry Data Security Standard (PCI DSS) policy for a simulated medical center | NIST Special Publication (SP) 800-53 Rev. 5 (AC-6, CA-5, CA-7, RA-3, RA-7), Risk Management Framework (RMF), Federal Information Security Modernization Act (FISMA), PCI DSS |
| [03-compliance-automation](03-compliance-automation) | Python tools: scan-to-POA&M generator and configuration drift checker | RA-5, SI-2, CM-6, CVSS v3.1, 17 unit tests |
| [04-incident-response-wazuh](04-incident-response-wazuh) | Cryptojacking investigation and containment | Wazuh Security Information and Event Management (SIEM), MITRE ATT&CK, NIST SP 800-61 |
| [05-pen-test-plan-evaluation](05-pen-test-plan-evaluation) | Evaluation of a hospital penetration test plan | NIST SP 800-115, Penetration Testing Execution Standard (PTES), Health Insurance Portability and Accountability Act (HIPAA), PCI DSS |
| [06-secure-network-design](06-secure-network-design) | Secure network design for a company merger | Defense in depth, least privilege, PCI DSS, General Data Protection Regulation (GDPR) |
| [07-system-security-plan](07-system-security-plan) | System Security Plan (41-control excerpt, Moderate baseline) for a simulated insurance platform | NIST RMF (SP 800-37), SP 800-53 Rev. 5, Federal Information Processing Standards (FIPS) 199, Authorization to Operate (ATO) documentation, continuous monitoring |
| [08-iso27001-isms](08-iso27001-isms) | International Organization for Standardization (ISO) 27001:2022 Statement of Applicability (93 controls) and Information Security Management System (ISMS) internal audit program | International Organization for Standardization/International Electrotechnical Commission (ISO/IEC) 27001 clauses 6.1.3 and 9.2, Annex A, ISO 19011, risk-based auditing |

## Quick start (compliance automation)

```bash
cd 03-compliance-automation
python3 -m unittest discover -s tests -v
python3 src/vuln_to_poam.py \
  --nessus sample_data/nessus_sample.csv \
  --openvas sample_data/openvas_sample.csv \
  --system "Star Insurance Co. (Simulated)" \
  --scan-date 2026-03-02 --as-of 2026-03-20 --out output
```

Requires Python 3.9+. Uses only the standard library; `openpyxl` is optional for the formatted `.xlsx` output.

## Contact

Oklahoma City, OK | noelndeh@gmail.com | [LinkedIn](https://linkedin.com/in/your-profile)

Abbreviations are spelled out on first use in each document. See [GLOSSARY.md](GLOSSARY.md) for the full list, including control family codes.
