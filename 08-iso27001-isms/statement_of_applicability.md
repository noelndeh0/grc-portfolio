# Statement of Applicability (SoA)

**Organization:** Star Insurance Company (simulated) | **Standard:** International Organization for Standardization/International Electrotechnical Commission (ISO/IEC) 27001:2022 Annex A (93 controls) | **Version:** 1.0 draft

> Simulated document based on an academic capstone. Statuses reflect what the capstone documents, not verified evidence. Controls marked Planned are gaps; "Confirm" items need a real answer from Human Resources (HR), Legal, or Facilities.

## Scope and approach

- **Information Security Management System (ISMS) scope (assumed):** the Star Insurance Claims and Policy Administration Platform, supporting infrastructure on Amazon Web Services (AWS), endpoints, and the people and vendors that handle policyholder data.
- **Method:** every Annex A control was considered against the risk register (`../01-capstone-security-assessment/risk_register.csv`). Controls are included unless the risk or business context makes them irrelevant.
- **Exclusions:** six development-related controls are excluded because Star runs vendor platforms and does no in-house software development. Revisit that assumption each year.
- **Authority:** the Chief Information Security Officer (CISO) owns the SoA; the Chief Executive Officer (CEO) approves it. Review at least annually and after any major change (ISO 27001 clause 6.1.3).

## Summary

| Status | Controls |
| --- | ---: |
| Implemented | 33 |
| Partially implemented | 29 |
| Inherited (AWS) | 5 |
| Planned | 20 |
| Not applicable | 6 |
| **Total** | **93** |

The Comma-Separated Values (CSV) version, [`statement_of_applicability.csv`](statement_of_applicability.csv), can be filtered and sorted.

## A.5 Organizational controls (37)

| Control | Name | Applicable | Justification | Status | Evidence and owner | Risk |
| --- | --- | --- | --- | --- | --- | --- |
| A.5.1 | Policies for information security | Yes | Required by National Association of Insurance Commissioners (NAIC) Model Law and RISK-010 | Partially implemented | SEC-001 to SEC-005 adopted; top-level information security policy still to be written. Owner: CISO | RISK-010 |
| A.5.2 | Information security roles and responsibilities | Yes | Needed to assign control ownership | Partially implemented | Roles defined in capstone (CSIRT, steering committee, data owners); no single ISMS roles document. Owner: CISO |  |
| A.5.3 | Segregation of duties | Yes | Reduces fraud and error risk with privileged accounts | Implemented | SEC-001: separate admin accounts, Privileged Access Management (PAM). Owner: CISO | RISK-004 |
| A.5.4 | Management responsibilities | Yes | Leadership must direct staff to follow policy | Partially implemented | Security steering committee meets monthly; no documented management commitment statement. Owner: CEO |  |
| A.5.5 | Contact with authorities | Yes | 72-hour regulator notification under NAIC Model Law | Implemented | SEC-002 notification path via Legal and Compliance. Owner: Legal and Compliance | RISK-007 |
| A.5.6 | Contact with special interest groups | Yes | Insurance sector is a frequent target | Planned | Join a financial-sector information sharing group. Owner: CISO |  |
| A.5.7 | Threat intelligence | Yes | Keeps detection current | Implemented | CrowdStrike Falcon Intelligence feeds into Splunk; quarterly threat briefings. Owner: Security Operations |  |
| A.5.8 | Information security in project management | Yes | Remediation runs as phased projects | Partially implemented | Project governance and risk handling in capstone; no formal security-in-projects requirement. Owner: Project Management Office (PMO) |  |
| A.5.9 | Inventory of information and other associated assets | Yes | Foundation for risk assessment (156 systems) | Partially implemented | System inventory reconciled to scans; information-asset inventory by classification tier still incomplete. Owner: Information Technology (IT) Operations | RISK-001 |
| A.5.10 | Acceptable use of information and other associated assets | Yes | Staff use of systems and data must be defined | Planned | Not among the five policies; write an acceptable use policy. Owner: HR and CISO |  |
| A.5.11 | Return of assets | Yes | Prevents retention of company assets after exit | Partially implemented | Account removal through Workday offboarding; physical asset return not evidenced. Owner: HR |  |
| A.5.12 | Classification of information | Yes | Personally Identifiable Information (PII), Protected Health Information (PHI), and financial data in scope | Implemented | SEC-005 four classification tiers. Owner: Data Owners | RISK-008 |
| A.5.13 | Labelling of information | Yes | Supports classification handling rules | Partially implemented | Handling rules by tier exist; labelling procedure not evidenced. Owner: Data Owners | RISK-008 |
| A.5.14 | Information transfer | Yes | Policyholder data moves to vendors and regulators | Partially implemented | Transport Layer Security (TLS) 1.3 for transit; no formal transfer procedure. Owner: Compliance |  |
| A.5.15 | Access control | Yes | Credential theft is the leading breach vector | Implemented | SEC-001 Role-Based Access Control (RBAC) and least privilege. Owner: CISO | RISK-004 |
| A.5.16 | Identity management | Yes | Needed for accountability | Implemented | Azure Active Directory (AD) with Workday-driven lifecycle. Owner: IT Operations | RISK-004 |
| A.5.17 | Authentication information | Yes | Weak authentication was a baseline finding | Implemented | SEC-001: 14-character passwords, breached-password screening, Multi-Factor Authentication (MFA). Owner: CISO | RISK-003 |
| A.5.18 | Access rights | Yes | Prevents access creep | Implemented | Quarterly recertification, just-in-time privileged access. Owner: System Owners | RISK-004 |
| A.5.19 | Information security in supplier relationships | Yes | 83 vendors, 37 critical | Implemented | SEC-004 tiered vendor assessments. Owner: Legal and Compliance | RISK-006 |
| A.5.20 | Addressing information security within supplier agreements | Yes | No contracts had security clauses at baseline | Implemented | SEC-004: security clauses, right to audit, 24-hour breach notice. Owner: Legal | RISK-006 |
| A.5.21 | Managing information security in the Information and Communication Technology (ICT) supply chain | Yes | Software and service dependencies | Partially implemented | Vendor tiering covers service providers; software supply chain review not evidenced. Owner: Procurement | RISK-006 |
| A.5.22 | Monitoring, review and change management of supplier services | Yes | Critical vendors hold policyholder data | Implemented | Annual reassessment of critical vendors (SOC 2 Type II, pen test results). Owner: Legal and Compliance | RISK-006 |
| A.5.23 | Information security for use of cloud services | Yes | Core systems moved to AWS | Partially implemented | Shared-responsibility model, Security Hub, Config; no cloud security policy. Owner: Chief Information Officer (CIO) | RISK-001 |
| A.5.24 | Information security incident management planning and preparation | Yes | Prior plan was outdated | Implemented | SEC-002 and Computer Security Incident Response Team (CSIRT) charter. Owner: CSIRT Commander | RISK-007 |
| A.5.25 | Assessment and decision on information security events | Yes | Alert triage drives response | Implemented | Splunk alerts triaged daily and ticketed. Owner: Security Operations | RISK-007 |
| A.5.26 | Response to information security incidents | Yes | Containment speed limits breach impact | Implemented | SEC-002: Endpoint Detection and Response (EDR) isolation, account revocation, firewall changes. Owner: CSIRT | RISK-007 |
| A.5.27 | Learning from information security incidents | Yes | Drives improvement | Implemented | Post-incident reviews and quarterly tabletop exercises. Owner: CSIRT Commander | RISK-007 |
| A.5.28 | Collection of evidence | Yes | Supports forensics and regulators | Implemented | EDR telemetry and Splunk retention (12 months hot, 36 cold). Owner: Security Operations | RISK-007 |
| A.5.29 | Information security during disruption | Yes | Availability of claims and policy services | Partially implemented | Three availability zones and backup testing; no documented continuity plan covering security. Owner: CIO |  |
| A.5.30 | ICT readiness for business continuity | Yes | 15-minute recovery target for critical applications | Partially implemented | Targets and tests exist; formal business continuity and disaster recovery plan not written. Owner: CIO |  |
| A.5.31 | Legal, statutory, regulatory and contractual requirements | Yes | NAIC Model Law #668, state law | Implemented | NAIC requirements mapped in RSA Archer. Owner: Legal and Compliance | RISK-010 |
| A.5.32 | Intellectual property rights | Yes | Software licensing obligations | Planned | Licence inventory not evidenced. Owner: Procurement |  |
| A.5.33 | Protection of records | Yes | Insurance records carry retention rules | Partially implemented | Log retention defined; records retention schedule not evidenced. Owner: Compliance |  |
| A.5.34 | Privacy and protection of PII | Yes | About 25,000 policyholders' PII and PHI | Partially implemented | Classification and encryption in place; no privacy impact assessment process. Owner: Privacy and Compliance Lead | RISK-008 |
| A.5.35 | Independent review of information security | Yes | Required by NAIC and good practice | Planned | Internal Audit Program in this folder. Owner: Compliance |  |
| A.5.36 | Compliance with policies, rules and standards for information security | Yes | Policies are only useful if followed | Partially implemented | Tool-based compliance reporting (Azure AD, CIS-CAT, Nessus); no periodic management attestation. Owner: CISO | RISK-010 |
| A.5.37 | Documented operating procedures | Yes | Repeatable operations | Partially implemented | Tool administration guides exist; procedures for other operations incomplete. Owner: IT Operations |  |

## A.6 People controls (8)

| Control | Name | Applicable | Justification | Status | Evidence and owner | Risk |
| --- | --- | --- | --- | --- | --- | --- |
| A.6.1 | Screening | Yes | Staff handle sensitive data | Planned | Confirm existing HR background-check practice and document it. Owner: HR |  |
| A.6.2 | Terms and conditions of employment | Yes | Security duties must be contractual | Planned | Confirm security clauses in employment terms. Owner: HR |  |
| A.6.3 | Information security awareness, education and training | Yes | 23% phishing click rate at baseline | Implemented | KnowBe4 training and monthly simulations. Owner: HR and Security Awareness | RISK-011 |
| A.6.4 | Disciplinary process | Yes | Enforces policy | Planned | Confirm a disciplinary process covers security violations. Owner: HR |  |
| A.6.5 | Responsibilities after termination or change of employment | Yes | Prevents misuse by former staff | Partially implemented | Workday offboarding removes access; post-employment duties not evidenced. Owner: HR |  |
| A.6.6 | Confidentiality or non-disclosure agreements | Yes | Staff and vendors see confidential data | Planned | Confirm NDAs in place. Owner: Legal |  |
| A.6.7 | Remote working | Yes | Remote access baseline had 15% MFA | Partially implemented | MFA and zero trust access in place; no remote working policy. Owner: CISO | RISK-003 |
| A.6.8 | Information security event reporting | Yes | Early reporting limits damage | Partially implemented | SEC-002 reporting duties defined; employee reporting channel not evidenced. Owner: CSIRT Commander | RISK-007 |

## A.7 Physical controls (14)

| Control | Name | Applicable | Justification | Status | Evidence and owner | Risk |
| --- | --- | --- | --- | --- | --- | --- |
| A.7.1 | Physical security perimeters | Yes | Offices house staff and equipment | Planned | Hosted systems rely on AWS facilities. Star's own offices were outside the capstone scope. Owner: Facilities |  |
| A.7.2 | Physical entry | Yes | Controls who enters offices | Planned | Hosted systems rely on AWS facilities. Star's own offices were outside the capstone scope. Owner: Facilities |  |
| A.7.3 | Securing offices, rooms and facilities | Yes | Protects sensitive areas | Planned | Hosted systems rely on AWS facilities. Star's own offices were outside the capstone scope. Owner: Facilities |  |
| A.7.4 | Physical security monitoring | Yes | Detects unauthorized access | Planned | Hosted systems rely on AWS facilities. Star's own offices were outside the capstone scope. Owner: Facilities |  |
| A.7.5 | Protecting against physical and environmental threats | Yes | Hosted systems in AWS data centers | Inherited (AWS) | AWS facilities; Star reviews AWS compliance reports annually. Owner: CIO |  |
| A.7.6 | Working in secure areas | Yes | Applies where sensitive work happens | Planned | Hosted systems rely on AWS facilities. Star's own offices were outside the capstone scope. Owner: Facilities |  |
| A.7.7 | Clear desk and clear screen | Yes | Staff handle PII at desks | Planned | Hosted systems rely on AWS facilities. Star's own offices were outside the capstone scope. Owner: Facilities |  |
| A.7.8 | Equipment siting and protection | Yes | Equipment protection | Inherited (AWS) | AWS for hosted equipment; office equipment not assessed. Owner: Facilities |  |
| A.7.9 | Security of assets off-premises | Yes | Laptops and remote work | Partially implemented | CrowdStrike EDR on endpoints; no off-premises asset procedure. Owner: IT Operations |  |
| A.7.10 | Storage media | Yes | Removable media risk | Planned | Define media handling procedure. Owner: IT Operations |  |
| A.7.11 | Supporting utilities | Yes | Availability of hosted systems | Inherited (AWS) | AWS power and cooling; multi-AZ design. Owner: CIO |  |
| A.7.12 | Cabling security | Yes | Network cabling in offices and data centers | Inherited (AWS) | AWS for hosted systems; office cabling upgrade covered in merger design not capstone. Owner: Facilities |  |
| A.7.13 | Equipment maintenance | Yes | Keeps equipment reliable | Inherited (AWS) | AWS for hosted equipment. Owner: CIO |  |
| A.7.14 | Secure disposal or re-use of equipment | Yes | Prevents data leakage from old devices | Planned | Write a disposal procedure. Owner: IT Operations |  |

## A.8 Technological controls (34)

| Control | Name | Applicable | Justification | Status | Evidence and owner | Risk |
| --- | --- | --- | --- | --- | --- | --- |
| A.8.1 | User endpoint devices | Yes | Endpoints reach PII | Implemented | CrowdStrike Falcon on all endpoints; CIS-CAT configuration checks. Owner: IT Operations |  |
| A.8.2 | Privileged access rights | Yes | Privilege misuse is high impact | Implemented | Just-in-time access through PAM, recorded sessions. Owner: CISO | RISK-004 |
| A.8.3 | Information access restriction | Yes | Least privilege for data | Implemented | SEC-001 role-based access. Owner: Data Owners | RISK-004 |
| A.8.4 | Access to source code | Not applicable | Star does not develop software in-house; claims and policy platforms are vendor products. Revisit if that changes | Not applicable | Exclusion rationale. Owner: CIO |  |
| A.8.5 | Secure authentication | Yes | Credential theft leads breaches | Implemented | Universal MFA; Microsoft Authenticator. Owner: CISO | RISK-003 |
| A.8.6 | Capacity management | Yes | Availability of core systems | Partially implemented | AWS elasticity; no formal capacity management procedure. Owner: IT Operations |  |
| A.8.7 | Protection against malware | Yes | Ransomware risk | Implemented | CrowdStrike Falcon EDR replaced signature antivirus. Owner: Security Operations |  |
| A.8.8 | Management of technical vulnerabilities | Yes | 1,247 findings at baseline; 187-day patch time | Implemented | SEC-003, weekly Nessus scans, 7/30/90-day Service Level Agreements (SLAs). Owner: IT Operations | RISK-001, RISK-002 |
| A.8.9 | Configuration management | Yes | Misconfiguration risk | Implemented | CloudFormation baselines, AWS Config, CIS-CAT. Owner: IT Operations | RISK-001 |
| A.8.10 | Information deletion | Yes | Retention and disposal of PII | Planned | Define deletion and retention rules. Owner: Data Owners |  |
| A.8.11 | Data masking | Yes | Limits PII exposure outside production | Planned | Decide where masking applies (reports, analytics). Owner: Data Owners |  |
| A.8.12 | Data leakage prevention | Yes | PII and PHI exfiltration risk | Planned | Evaluate Data Loss Prevention (DLP) in the EDR and cloud tooling. Owner: CISO |  |
| A.8.13 | Information backup | Yes | Recovery from ransomware and failure | Implemented | AWS automated backups; daily restore tests. Owner: IT Operations |  |
| A.8.14 | Redundancy of information processing facilities | Yes | Availability target | Implemented | Three availability zones. Owner: CIO |  |
| A.8.15 | Logging | Yes | Needed for detection and forensics | Implemented | Splunk ingests 15 log sources; retention 12 and 36 months. Owner: Security Operations |  |
| A.8.16 | Monitoring activities | Yes | Detects anomalous behavior | Implemented | Splunk correlation, GuardDuty, EDR. Owner: Security Operations |  |
| A.8.17 | Clock synchronization | Yes | Log correlation needs consistent time | Planned | Confirm time synchronization across sources. Owner: IT Operations |  |
| A.8.18 | Use of privileged utility programs | Yes | Utilities can bypass controls | Partially implemented | PAM controls privileged sessions; utility restrictions not evidenced. Owner: IT Operations | RISK-004 |
| A.8.19 | Installation of software on operational systems | Yes | Prevents unauthorized software | Partially implemented | Endpoint Configuration Manager and EDR; no written installation rule. Owner: IT Operations |  |
| A.8.20 | Networks security | Yes | 847 open ports at baseline | Implemented | Palo Alto firewalls, deny-by-default rules. Owner: Network Administrators | RISK-005 |
| A.8.21 | Security of network services | Yes | Network services supplied by providers | Partially implemented | AWS and carrier services used; service agreements not reviewed for security. Owner: Network Administrators | RISK-005 |
| A.8.22 | Segregation of networks | Yes | Limits lateral movement | Implemented | AWS security groups and micro-segmentation. Owner: Network Administrators | RISK-005 |
| A.8.23 | Web filtering | Yes | Reduces malicious site access | Implemented | Palo Alto Uniform Resource Locator (URL) filtering. Owner: Network Administrators |  |
| A.8.24 | Use of cryptography | Yes | Protects PII at rest and in transit | Partially implemented | AES-256 and TLS 1.3 in place; key management procedure missing (POA&M SIC-POAM-001). Owner: CISO | RISK-008 |
| A.8.25 | Secure development life cycle | Not applicable | No in-house software development. Revisit if that changes | Not applicable | Exclusion rationale. Owner: CIO |  |
| A.8.26 | Application security requirements | Yes | Applies when buying or migrating applications | Partially implemented | Security clauses in vendor contracts; no standard application security requirements list. Owner: CIO |  |
| A.8.27 | Secure system architecture and engineering principles | Yes | Zero trust and defense in depth design | Partially implemented | Architecture principles applied in the capstone design; not captured as a standard. Owner: CIO |  |
| A.8.28 | Secure coding | Not applicable | No in-house software development. Revisit if that changes | Not applicable | Exclusion rationale. Owner: CIO |  |
| A.8.29 | Security testing in development and acceptance | Yes | Migrated systems need acceptance testing | Partially implemented | Pre- and post-migration scans and exploit validation; no acceptance test standard. Owner: IT Operations |  |
| A.8.30 | Outsourced development | Not applicable | No outsourced software development. Revisit if that changes | Not applicable | Exclusion rationale. Owner: CIO |  |
| A.8.31 | Separation of development, test and production environments | Not applicable | No in-house development or test environments. Revisit if that changes | Not applicable | Exclusion rationale. Owner: CIO |  |
| A.8.32 | Change management | Yes | Changes can introduce risk | Partially implemented | CloudFormation and ticketing in Jira Service Management; no written change management policy. Owner: IT Operations |  |
| A.8.33 | Test information | Not applicable | No test environments using production data. Revisit with 8.31 | Not applicable | Exclusion rationale. Owner: CIO |  |
| A.8.34 | Protection of information systems during audit testing | Yes | Scans and penetration tests touch production | Implemented | Testing scheduled in approved maintenance windows with emergency contacts. Owner: Information System Security Officer (ISSO) |  |

## Approval

| Role | Name | Signature | Date |
| --- | --- | --- | --- |
| ISMS Owner (CISO) | [Name] | | |
| Top Management (CEO) | [Name] | | |
