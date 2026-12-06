# PCI DSS Policy: Fielder Medical Center (Simulated)

## 1. Objectives and scope
Protect cardholder data, harden systems, and reduce risk from handling sensitive information. Applies to all personnel, technology, and third-party vendors involved with point-of-sale (POS) systems and connected network infrastructure.

## 2. Requirements, roles, and responsibilities

| Area | Policy requirements | Responsible roles |
| --- | --- | --- |
| Point of Sale (POS) security | Remove vendor defaults; encrypt cardholder data in transit; antivirus and Intrusion Detection System (IDS)/IPS on POS devices; unique user IDs with role-based access | System Administrators (configuration, RBAC); Information Technology (IT) Security/Compliance (endpoint protection, updates, periodic audits and vulnerability testing) |
| Firewalls and passwords | Firewalls segment cardholder data from other networks; deny-all, allow-specific rules; change all vendor defaults; passwords of at least 12 characters with mixed character types; no reuse; lock out after 3 failed attempts | Network Administrators (deploy, review rules); IT Security Operations (penetration tests, password compliance); Chief Information Security Officer (CISO) (approves firewall rules) |
| Authentication and Personally Identifiable Information (PII) | Multi-Factor Authentication (MFA) for all users and external stakeholders using the web portal; PII encrypted at rest (AES-256 or stronger) and in transit (TLS 1.2 or higher); secure portal authentication | IT Security Team (MFA, encryption); Data Privacy Officer (oversees encryption and access for PII) |

## 3. Maintenance and review
- **Audits:** quarterly review of POS, firewall, password, and MFA configurations.
- **Updates:** reviewed at least annually to track Payment Card Industry Data Security Standard (PCI DSS) changes.
- **Training:** regular staff training on PCI DSS, secure passwords, and data protection.

## 4. Approval
FMC executive leadership and the compliance team approve this policy. All staff, administrators, and stakeholders must follow it.
