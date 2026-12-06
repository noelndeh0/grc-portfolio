# System Security Plan (SSP)

**System:** Star Insurance Claims and Policy Administration Platform (SIC-PAP)
**Organization:** Star Insurance Company (simulated regional insurer)
**Baseline:** National Institute of Standards and Technology (NIST) Special Publication (SP) 800-53 Rev. 5 Moderate
**Document version:** 1.0 (draft) | **Prepared by:** Noel Ndeh, M.S. Cybersecurity and Information Assurance

> **Simulated document.** Star Insurance Company and every system, name, and figure here are fictional, drawn from an academic capstone project. This SSP demonstrates RMF documentation skills; it is not an authorization package for a real system. Items shown as "[Name]" are placeholders.

---

## 1. System identification

| Item | Value |
| --- | --- |
| System name / acronym | Star Insurance Claims and Policy Administration Platform / SIC-PAP |
| System type | Major application hosted on Amazon Web Services (AWS) (infrastructure as a service) |
| Operational status | Operational (migrated from legacy on-premises servers) |
| Business function | Policy administration, claims processing, customer service, financial management |
| Users | About 150 employees; approximately 25,000 policyholders (indirect, via notices and portal) |
| Regulatory drivers | National Association of Insurance Commissioners (NAIC) Insurance Data Security Model Law (#668), state insurance regulations, breach notification (72 hours) |
| Frameworks | NIST SP 800-37 Rev. 2 (RMF), NIST SP 800-53 Rev. 5, NIST Cybersecurity Framework (CSF), Center for Internet Security (CIS) Controls v8 |

## 2. Roles and responsibilities

| Role | Holder | Responsibility |
| --- | --- | --- |
| Authorizing Official (AO) | [Name], Chief Executive Officer | Accepts residual risk; grants Authorization to Operate (ATO) |
| System Owner | [Name], Chief Information Officer | Owns the system, budget, and POA&M closure |
| Information System Security Officer (ISSO) | [Name], Security Analyst | Maintains this SSP, monitors controls, manages POA&M |
| Chief Information Security Officer (CISO) | [Name] | Security program, policy approval, incident escalation |
| Data Owner | [Name], VP Claims | Classifies data and approves access |
| Privacy / Compliance Lead | [Name], Legal and Compliance | NAIC Model Law compliance, regulator contact |
| Computer Security Incident Response Team (CSIRT) Commander | [Name] | Leads incident response |

## 3. System categorization (FIPS 199 / NIST SP 800-60)

| Information type | Confidentiality | Integrity | Availability |
| --- | --- | --- | --- |
| Policyholder Personally Identifiable Information (PII) | Moderate | Moderate | Low |
| Protected health information (claims) | Moderate | Moderate | Moderate |
| Financial and payment data | Moderate | Moderate | Moderate |
| **System (high-water mark)** | **Moderate** | **Moderate** | **Moderate** |

**Rationale.** A breach would expose thousands of policyholder records and create serious regulatory and legal harm, but would not threaten life or national security, which supports Moderate rather than High. The Moderate baseline applies.

## 4. System description

SIC-PAP is the core business application suite for policy administration, claims processing, customer service, and financial management. After a capstone-driven remediation, it runs on AWS across three availability zones. Staff reach it through Azure AD single sign-on with Multi-Factor Authentication (MFA).

### 4.1 Authorization boundary

```
 Internet / remote users           Corporate users
        |                                 |
   [Palo Alto firewalls: threat prevention, URL filtering]
        |                                 |
   +----+---------------- AUTHORIZATION BOUNDARY -------------------+
   |    AWS VPC (3 AZs, software-defined segmentation)              |
   |   +-------------+   +--------------------+   +--------------+  |
   |   | Web / portal|-->| Policy & Claims app|-->| Databases    |  |
   |   +-------------+   +--------------------+   | (AES-256,KMS)|  |
   |        security groups enforce least privilege+--------------+  |
   |   Security Hub | GuardDuty | Config | CloudTrail | Shield Adv.   |
   +--------------------------------------------------------------- +
        |  logs                |  telemetry            |  identity
   [Splunk ES]           [CrowdStrike Falcon]      [Azure AD + PAM]
```

### 4.2 Components and tools

| Function | Component |
| --- | --- |
| Compute / hosting | AWS (VPC, security groups, CloudFormation infrastructure as code) |
| Identity | Azure Active Directory, Microsoft Authenticator (MFA), Microsoft Identity Manager (privileged sessions) |
| Endpoint | CrowdStrike Falcon Endpoint Detection and Response (EDR) on all endpoints; Microsoft Endpoint Configuration Manager (patching) |
| Monitoring | Splunk Enterprise Security (15 log sources), PagerDuty alerting |
| Vulnerability management | Tenable Nessus / Security Center (weekly scans), CIS-CAT |
| Cloud security | AWS Security Hub, GuardDuty, Config, CloudTrail, Shield Advanced, Key Management Service (KMS) |
| Governance, Risk, and Compliance (GRC) and workflow | RSA Archer, Jira Service Management, KnowBe4, Power BI |

### 4.3 Interconnections and external services

| Connected party | Purpose | Data | Security arrangement |
| --- | --- | --- | --- |
| Claims processing platform vendor | Claims handling | Policyholder PII and PHI | Contract security clauses, annual assessment, System and Organization Controls (SOC) 2 Type II, 24-hour breach notification (SEC-004) |
| Policy administration vendor | Policy data processing | Policyholder PII | Same as above |
| AWS | Hosting | All system data | Shared responsibility model; physical and environmental controls inherited |
| State Department of Insurance | Regulatory reporting | Breach notices | Via Legal and Compliance; 72-hour timeline |

## 5. Control inheritance

| Source | Inherited controls | Basis |
| --- | --- | --- |
| AWS (provider) | PE-2 through PE-6, PE-8 through PE-15, PE-18, MA-6 (facility); part of CP-6, CP-7, SC-5 | Provider compliance reports; Star reviews them annually |
| Common (Star enterprise) | PL-1, PS family, AT family, PM family | Enterprise policies and Human Resources (HR) processes |
| System-specific | AC, AU, CM, IA, IR, RA, SC, SI families | Implemented and assessed for SIC-PAP |

## 6. Control implementation summary

Status values: **Implemented**, **Partially implemented**, **Inherited**, **Planned**.

| Status | Controls in this excerpt |
| --- | ---: |
| Implemented | 38 |
| Partially implemented | 1 |
| Inherited | 2 |

## 7. Control implementation statements (excerpt)

The full Moderate baseline has more than 250 controls and enhancements. This excerpt documents 41 representative controls across the major families, written the way an assessor expects.

### Access Control (AC)

| Control | Status | Responsible | Implementation statement |
| --- | --- | --- | --- |
| AC-2 Account Management | Implemented | ISSO, HR | Accounts are provisioned through Workday onboarding and removed at offboarding. Privileged and standard accounts are separate. Access is recertified quarterly. |
| AC-3 Access Enforcement | Implemented | Information Technology (IT) Operations | Role-based access control in Azure AD and AWS Identity and Access Management (IAM) enforces approved authorizations. Policy SEC-001 defines roles. |
| AC-5 Separation of Duties | Implemented | CISO | Administrative, security-monitoring, and audit duties are assigned to different roles; administrators use separate admin accounts. |
| AC-6 Least Privilege | Implemented | CISO | Users receive only the access their role needs. Privileged access is granted just in time through Privileged Access Management and recertified quarterly. AWS security groups allow only required ports and sources. |
| AC-17 Remote Access | Implemented | IT Operations | All remote access requires MFA and passes through the firewall boundary. Baseline had MFA on only 15% of remote users; coverage is now universal. |

### Awareness and Training (AT)

| Control | Status | Responsible | Implementation statement |
| --- | --- | --- | --- |
| AT-2 Literacy Training and Awareness | Implemented | HR, Security Awareness | KnowBe4 delivers annual training and phishing simulations with department-specific templates. Click rate is tracked against the 23% baseline. |
| AT-3 Role-Based Training | Implemented | CISO | IT and security staff receive training on Nessus, CrowdStrike, and Splunk. The CSIRT trains annually on incident handling and evidence handling. |

### Audit and Accountability (AU)

| Control | Status | Responsible | Implementation statement |
| --- | --- | --- | --- |
| AU-2 Event Logging | Implemented | ISSO | Splunk collects logs from 15 sources, including firewalls, Windows Event Logs, Linux syslog, and AWS CloudTrail. Logged events include authentication, privilege use, and configuration change. |
| AU-6 Audit Record Review | Implemented | Security Operations | Analysts review Splunk alerts each morning and document them in the ticketing system. Correlation rules map to MITRE ATT&CK. Critical alerts page on-call staff through PagerDuty. |
| AU-9 Protection of Audit Information | Implemented | Security Operations | Logs are centrally stored in Splunk with restricted administrative access, separate from the systems that generate them. |
| AU-11 Audit Record Retention | Implemented | ISSO | Logs are kept 12 months hot and 36 months cold, in line with NIST SP 800-92. |

### Assessment, Authorization, and Monitoring (CA)

| Control | Status | Responsible | Implementation statement |
| --- | --- | --- | --- |
| CA-2 Control Assessments | Implemented | ISSO | Controls were assessed with Nessus, OpenVAS, CIS-CAT, Burp Suite, and Metasploit validation per NIST SP 800-115, and gaps were mapped in RSA Archer. |
| CA-5 Plan of Action and Milestones | Implemented | ISSO | Weaknesses are tracked in the POA&M (Section 9) with owners, milestones, and due dates, and reviewed monthly. |
| CA-7 Continuous Monitoring | Implemented | ISSO | Weekly authenticated scans, Security Hub and Config monitoring, Splunk dashboards, and monthly metrics to the steering committee (Section 10). |

### Configuration Management (CM)

| Control | Status | Responsible | Implementation statement |
| --- | --- | --- | --- |
| CM-2 Baseline Configuration | Implemented | IT Operations | Infrastructure is deployed from CloudFormation templates. CIS benchmarks are the configuration baseline, verified by CIS-CAT. |
| CM-6 Configuration Settings | Implemented | IT Operations | AWS Config and Security Hub monitor settings against CIS benchmarks and flag drift. |
| CM-7 Least Functionality | Implemented | Network Administrators | Unneeded ports and services were closed or filtered after the baseline found 847 open ports across 23 exposed services. Deny-by-default rules apply. |
| CM-8 System Component Inventory | Implemented | IT Operations | Assets are inventoried in the Configuration Management Database (CMDB) and reconciled against scan results. |

### Contingency Planning (CP)

| Control | Status | Responsible | Implementation statement |
| --- | --- | --- | --- |
| CP-9 System Backup | Implemented | IT Operations | AWS automated backups run on schedule. Daily automated restore tests in an isolated environment verify recoverability. |
| CP-10 System Recovery | Implemented | IT Operations | Redundant infrastructure across three availability zones targets a 15-minute recovery time objective for critical applications. |

### Identification and Authentication (IA)

| Control | Status | Responsible | Implementation statement |
| --- | --- | --- | --- |
| IA-2 Identification and Authentication | Implemented | CISO | MFA through Microsoft Authenticator is required for all users and all access methods. |
| IA-5 Authenticator Management | Implemented | CISO | Passwords follow NIST SP 800-63B: 14-character minimum, no forced composition rules or periodic rotation, screening against breached-password lists. Default vendor credentials must be changed before deployment. |

### Incident Response (IR)

| Control | Status | Responsible | Implementation statement |
| --- | --- | --- | --- |
| IR-2 Incident Response Training | Implemented | CSIRT Commander | The CSIRT trains annually and runs quarterly tabletop exercises. |
| IR-4 Incident Handling | Implemented | CSIRT Commander | Handling follows NIST SP 800-61 Rev. 2. Containment uses CrowdStrike host isolation, Azure AD account revocation, or firewall rule changes. Recovery uses verified clean backups. |
| IR-6 Incident Reporting | Implemented | Legal and Compliance | Regulators are notified within 72 hours as required by the NAIC Model Law. |
| IR-8 Incident Response Plan | Implemented | CISO | Policy SEC-002 replaced the 2019 plan, which had covered about 30% of NIST SP 800-61 requirements. |

### Risk Assessment (RA)

| Control | Status | Responsible | Implementation statement |
| --- | --- | --- | --- |
| RA-2 Security Categorization | Implemented | Data Owner | Data Classification Policy SEC-005 defines four tiers; this system is categorized Moderate (Section 3). |
| RA-3 Risk Assessment | Implemented | CISO | A risk register scores findings by Common Vulnerability Scoring System (CVSS) v3.1 and likelihood x impact. Assessments repeat annually following NIST SP 800-30. |
| RA-5 Vulnerability Monitoring and Scanning | Implemented | IT Operations | Weekly Nessus scans. Remediation Service Level Agreements (SLAs): Critical 7 days, High 30 days, Medium 90 days (SEC-003). |

### System and Services Acquisition (SA) and Supply Chain (SR)

| Control | Status | Responsible | Implementation statement |
| --- | --- | --- | --- |
| SA-9 External System Services | Implemented | Legal and Compliance | Vendors are risk-tiered and assessed in RSA Archer. Critical vendors need SOC 2 Type II reports, security contract clauses, right to audit, and 24-hour breach notification (SEC-004). |
| SA-22 Unsupported System Components | Implemented | CIO | The 12 Windows Server 2008 R2 and 8 CentOS 6 servers were migrated to supported AWS platforms. |

### System and Communications Protection (SC) and System Integrity (SI)

| Control | Status | Responsible | Implementation statement |
| --- | --- | --- | --- |
| SC-7 Boundary Protection | Implemented | Network Administrators | Palo Alto firewalls filter inbound and outbound traffic. AWS security groups and Virtual Private Cloud (VPC) design segment applications to limit lateral movement. |
| SC-8 Transmission Confidentiality | Implemented | IT Operations | Transport Layer Security (TLS) 1.3 with strict cipher-suite enforcement protects data in transit. |
| SC-12 Cryptographic Key Management | **Partially implemented** | CISO | AWS KMS manages keys with annual rotation. A formal Key Management Procedure is not yet documented (POA&M item SIC-POAM-001). |
| SC-28 Protection of Information at Rest | Implemented | IT Operations | AES-256 encryption on all sensitive data stores, with keys in AWS KMS. |
| SI-2 Flaw Remediation | Implemented | IT Operations | Microsoft Endpoint Configuration Manager deploys patches within SEC-003 timelines. Baseline critical-patch time was 187 days. |
| SI-3 Malicious Code Protection | Implemented | Security Operations | CrowdStrike Falcon EDR replaced signature-based antivirus on all endpoints, with automated isolation. |
| SI-4 System Monitoring | Implemented | Security Operations | Splunk correlation, CrowdStrike behavioral detection, and GuardDuty threat detection monitor the system continuously. |
| SI-7 Software and Information Integrity | Implemented | Security Operations | File integrity monitoring on critical systems alerts the Security Information and Event Management (SIEM) on unauthorized changes. |

### Physical and Environmental (PE)

| Control | Status | Responsible | Implementation statement |
| --- | --- | --- | --- |
| PE-2 Physical Access Authorizations | Inherited | AWS | Data-center physical access is controlled by AWS. Star reviews AWS compliance reports annually. |
| PE-13 Fire Protection | Inherited | AWS | Provided by AWS data-center facilities. |

## 8. Residual risk and assessor notes

- The excerpt shows documentation of the key controls; a full SSP would also cover the PS, PM, MP, MA, PL, and PT families and all enhancements.
- Status values reflect the target state described in the project design. A real assessment would verify each statement with evidence (screenshots, configurations, scan results, interviews) before the AO relies on it.
- The source project cites both 150 and 157 users and gives different daily log volumes. This SSP uses "about 150" and omits log volume until verified.

## 9. Plan of Action and Milestones (open items)

| POA&M Identifier (ID) | Control | Weakness | Risk | Milestones | Owner | Due |
| --- | --- | --- | --- | --- | --- | --- |
| SIC-POAM-001 | SC-12 | No formal Key Management Procedure (about 2% NAIC Model Law documentation gap, Section 5.C.3) | Low | 1) Draft procedure; 2) Configure automated AWS KMS rotation with documentation; 3) Update Data Classification Policy SEC-005 to reference it | CISO | 30 days from SSP approval |

Operational findings from weekly scans are tracked with the generator in [`../03-compliance-automation`](../03-compliance-automation).

## 10. Continuous monitoring strategy

| Activity | Frequency | Tool | Control |
| --- | --- | --- | --- |
| Authenticated vulnerability scans | Weekly | Tenable Nessus | RA-5, CA-7 |
| Configuration compliance | Continuous | AWS Config, Security Hub, CIS-CAT | CM-6, CA-7 |
| Security event review | Daily | Splunk ES, PagerDuty | AU-6, SI-4 |
| Patch compliance report | Weekly (target 95%) | Endpoint Configuration Manager | SI-2 |
| Access recertification | Quarterly | Azure AD, PAM | AC-2, AC-6 |
| Incident tabletop exercise | Quarterly | CSIRT | IR-2, IR-3 |
| Phishing simulation | Monthly | KnowBe4 | AT-2 |
| Security metrics to steering committee | Monthly | Splunk, Power BI | CA-7, PM-6 |
| POA&M review | Monthly | RSA Archer | CA-5 |
| Full risk assessment and SSP review | Annually and on major change | RSA Archer | RA-3, PL-2 |

## 11. Approval

| Role | Name | Signature | Date |
| --- | --- | --- | --- |
| System Owner | [Name] | | |
| ISSO | [Name] | | |
| CISO | [Name] | | |
| Authorizing Official | [Name] | | |

## References

- NIST SP 800-37 Rev. 2, Risk Management Framework for Information Systems and Organizations
- NIST SP 800-53 Rev. 5, Security and Privacy Controls for Information Systems and Organizations
- NIST SP 800-53B, Control Baselines for Information Systems and Organizations
- NIST SP 800-60 Vol. 1 Rev. 1, Guide for Mapping Types of Information and Information Systems to Security Categories
- NIST SP 800-63B, Digital Identity Guidelines: Authentication and Lifecycle Management
- NIST SP 800-115, Technical Guide to Information Security Testing and Assessment
- Federal Information Processing Standards (FIPS) 199, Standards for Security Categorization of Federal Information and Information Systems
- NAIC Insurance Data Security Model Law (#668)
