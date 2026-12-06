# ISMS Internal Audit Program

**Organization:** Star Insurance Company (simulated) | **Standard:** International Organization for Standardization/International Electrotechnical Commission (ISO/IEC) 27001:2022, clause 9.2 | **Guidance:** International Organization for Standardization (ISO) 19011:2018 | **Version:** 1.0 draft | **Program period:** calendar year 2027

> Simulated document based on an academic capstone. Names, dates, and roles are placeholders. It shows how an internal audit program is designed, not an audit that took place.

## 1. Purpose and scope

The program gives top management objective evidence that the Information Security Management System (ISMS) conforms to ISO/IEC 27001:2022 and to Star's own requirements, and that it is effectively implemented and maintained.

- **In scope:** all ISMS clauses (4 to 10), every Annex A control marked applicable in the [Statement of Applicability](statement_of_applicability.md), policies SEC-001 to SEC-005, and the National Association of Insurance Commissioners (NAIC) Insurance Data Security Model Law (#668) requirements mapped in RSA Archer.
- **ISMS scope audited:** the Claims and Policy Administration Platform, its Amazon Web Services (AWS) infrastructure, endpoints, and the people and vendors that handle policyholder data.
- **Out of scope:** the six excluded development controls (SoA), unless the exclusion rationale changes.

## 2. Roles, independence, and competence

| Role | Holder | Responsibility |
| --- | --- | --- |
| Top management | Chief Executive Officer (CEO) | Approves the program and resources; receives results (clause 9.3) |
| Audit program manager | Legal and Compliance Lead | Owns this document, schedules audits, tracks findings to closure |
| Lead auditor | [Name] | Plans and leads each audit; signs the report |
| Auditors | [Names] | Collect and evaluate evidence |
| Auditees | Control owners named in the SoA | Provide evidence, agree actions |

**Independence rule (clause 9.2):** nobody audits their own work. The Chief Information Security Officer (CISO) and Information System Security Officer (ISSO) design and run the ISMS, so they are auditees only. Auditors come from Compliance, Internal Audit, or an external firm. If staff are too few, use an external auditor for at least one cycle per year.

**Competence:** lead auditors need ISO/IEC 27001 Lead Auditor (or equivalent) training and knowledge of the ISMS scope. Auditors need ISO 27001 Internal Auditor training. Competence records are kept under clause 7.2.

## 3. Audit criteria

1. ISO/IEC 27001:2022 clauses 4 to 10 and applicable Annex A controls.
2. Star policies SEC-001 to SEC-005 and the procedures they reference.
3. NAIC Insurance Data Security Model Law (#668) and applicable state requirements.
4. Contractual security obligations (cyber insurance carrier, critical vendors).

## 4. Program objectives and metrics

| Objective | Measure | Target |
| --- | --- | --- |
| Every ISMS clause and applicable control audited at least once per 3-year cycle | Coverage of the cycle plan | 100% |
| High-risk areas audited every year | Risk register items rated High or Critical with an audit in the year | 100% |
| Audit plan delivered | Audits completed on schedule | 90% or more |
| Findings closed on time | Closed within agreed due date | 90% or more |
| Corrective actions effective | Repeat findings from the previous audit | 0 |

## 5. Risk-based audit schedule

Frequency follows risk: areas tied to Critical or High risks in the [risk register](../01-capstone-security-assessment/risk_register.csv) are audited every year; the rest once in three years. Revise the plan after a major incident, organizational change, or change to the SoA.

| # | Audit area | ISO 27001 clauses / Annex A | Risk basis | Frequency | 2027 quarter |
| --- | --- | --- | --- | --- | --- |
| 1 | ISMS governance: scope, policy, roles, risk assessment and treatment, SoA | 4, 5, 6.1, 6.2 | RISK-009, RISK-010 | Annual | Q1 |
| 2 | Access control and authentication | A.5.15-A.5.18, A.8.2, A.8.3, A.8.5, A.5.3 | RISK-003, RISK-004 | Annual | Q1 |
| 3 | Vulnerability, patch, and configuration management | A.8.8, A.8.9, A.8.19, A.8.32 | RISK-001, RISK-002 | Annual | Q2 |
| 4 | Incident management and event reporting | A.5.24-A.5.28, A.6.8 | RISK-007 | Annual | Q2 |
| 5 | Supplier and cloud security | A.5.19-A.5.23 | RISK-006 | Annual | Q3 |
| 6 | Network security and logging | A.8.15, A.8.16, A.8.20-A.8.23 | RISK-005 | Annual | Q3 |
| 7 | Data classification, privacy, and cryptography | A.5.12-A.5.14, A.5.34, A.8.10, A.8.24 | RISK-008 | Annual | Q3 |
| 8 | People: awareness, Human Resources (HR) security | A.6.1-A.6.7, clauses 7.2, 7.3 | RISK-011 | Annual | Q4 |
| 9 | Resilience: backup, continuity, redundancy | A.5.29, A.5.30, A.8.13, A.8.14 | Availability | Every 3 years (cycle year 1) | Q4 |
| 10 | Physical security of Star offices | A.7.1-A.7.14 | Not yet assessed | Every 3 years (cycle year 1) | Q4 |
| 11 | Performance evaluation and improvement: monitoring, management review, corrective action | 9.1, 9.3, 10 | All | Annual | Q4 |
| 12 | Follow-up of open nonconformities | 10.2 | All | Each quarter | Q1-Q4 |

## 6. Audit process

Each audit follows the same seven steps.

1. **Plan.** The lead auditor issues an audit plan at least 10 working days ahead: objectives, scope, criteria, team, dates, auditees, and the evidence list (template in Appendix A).
2. **Opening meeting.** Confirm scope, schedule, confidentiality, and how findings will be graded.
3. **Collect evidence.** Interviews, document and record review, observation, and technical checks (for example, re-running a Nessus scan, sampling Azure AD accounts, checking Splunk retention). Use sampling: at least 5 items or 10% of the population, whichever is larger, and always sample high-risk items.
4. **Evaluate.** Compare evidence with the criteria and grade each result using Section 7.
5. **Closing meeting.** Present findings; auditees confirm factual accuracy.
6. **Report.** Issue the report within 10 working days (outline in Appendix C) to the audit program manager, auditees, the CISO, and top management.
7. **Follow up.** Auditees submit a root cause and corrective action plan; the program manager tracks it in the Plan of Action and Milestones (POA&M) until the auditor verifies closure.

## 7. Findings and corrective action

| Grade | Definition | Response deadline | Corrective action due |
| --- | --- | --- | --- |
| Major nonconformity | A requirement is not met, or a control failure leaves a high risk unmanaged | 5 working days | 30 days |
| Minor nonconformity | An isolated or low-risk lapse against a requirement | 10 working days | 90 days |
| Observation | A weakness that may become a nonconformity | 15 working days | Next audit cycle |
| Opportunity for improvement | A suggestion; no requirement breached | Optional | Optional |
| Conformity | Evidence shows the requirement is met | None | None |

Corrective actions state the root cause, containment, fix, owner, and due date. They are recorded as POA&M items so ISMS findings and security findings share one tracker. Overdue Major nonconformities escalate to the CEO. Three or more Major nonconformities in a single audit trigger an unscheduled follow-up audit within 90 days.

## 8. Audit checklists

Use these as a starting point; add questions from the SoA row for each control audited.

| Area | Audit question | Evidence to request |
| --- | --- | --- |
| Clause 4.3 | Is the ISMS scope documented and does it match the systems actually in use? | Scope statement; system inventory; network diagram |
| Clause 5.2 | Is the information security policy approved by top management and communicated? | Signed policy; staff acknowledgements |
| Clause 6.1.2 | Is a repeatable risk assessment method defined and applied on schedule? | Methodology; latest risk register; criteria for acceptable risk |
| Clause 6.1.3 | Does the SoA list all 93 controls, with reasons, and does it match the risk treatment plan? | SoA; risk treatment plan; approval record |
| Clause 6.2 | Are security objectives measurable and monitored? | Objectives list; Key Performance Indicator (KPI) dashboard |
| Clause 9.3 | Does management review cover all required inputs and record decisions? | Meeting minutes; action log |
| A.5.15 / A.5.18 | Are access rights reviewed quarterly and removed on time? | Recertification records; sample of 5 leavers' account removal dates |
| A.5.17 / A.8.5 | Is Multi-Factor Authentication (MFA) enforced for all users and access methods? | Azure Active Directory (AD) conditional access settings; sample of sign-in logs |
| A.8.2 | Are privileged sessions approved, time-limited, and recorded? | Privileged Access Management (PAM) requests; session recordings for 3 samples |
| A.8.8 | Are Critical, High, and Medium vulnerabilities fixed within 7, 30, and 90 days? | Latest Nessus report; patch deployment logs; POA&M aging report |
| A.8.9 | Are baseline configurations defined and drift detected? | CloudFormation templates; AWS Config and CIS-CAT reports |
| A.8.15 / A.8.16 | Are logs collected from all 15 sources, retained 12 and 36 months, and alerts reviewed daily? | Splunk source list; retention settings; alert review tickets |
| A.5.24-A.5.27 | Was the incident plan tested and are lessons learned acted on? | Tabletop records; last incident report; resulting changes |
| A.5.19-A.5.22 | Are critical vendors assessed annually and do contracts include security clauses? | Vendor register; System and Organization Controls (SOC) 2 reports; contract samples for 5 critical vendors |
| A.5.23 | Are cloud responsibilities defined and AWS compliance reports reviewed? | Shared-responsibility matrix; AWS audit report review notes |
| A.5.12 / A.8.24 | Is data classified, encrypted at rest and in transit, and are keys managed under a documented procedure? | Classification register; Key Management Service (KMS) settings; Key Management Procedure |
| A.8.13 | Are backups tested by restoring? | Daily restore test logs; one live restore witnessed |
| A.6.3 | Do staff complete awareness training and are phishing results tracked? | Training completion report; simulation click rates |
| A.6.1 / A.6.5 | Are staff screened and are exit duties enforced? | HR screening records for 5 new hires; offboarding checklists |
| A.7.2 / A.7.14 | Is office entry controlled and are retired devices wiped? | Visitor logs; access card list; disposal certificates |
| Clause 10.2 | Were previous nonconformities fixed and verified? | Prior audit report; corrective action records; closure evidence |

## 9. Records and confidentiality

The program manager keeps audit plans, working notes, evidence references, reports, and corrective action records for three years, matching one program cycle, in the document management system with access limited to the audit team and top management. Auditors treat evidence containing Personally Identifiable Information (PII), Protected Health Information (PHI), or credentials as confidential and record references to it, not copies.

## 10. Program review

The program manager reviews the program once a year and reports to top management as an input to the management review (clause 9.3): audits completed against plan, findings by grade, closure timeliness, repeat findings, and any change needed to scope, frequency, or auditor resources.

## Appendix A: Audit plan template

| Field | Entry |
| --- | --- |
| Audit reference | IA-2027-[nn] |
| Audit area and objectives | |
| Scope and criteria | |
| Lead auditor and team | |
| Auditees | |
| Dates and locations | |
| Evidence requested | |
| Previous findings to verify | |
| Approved by (program manager) | |

## Appendix B: Finding record template

| Field | Entry |
| --- | --- |
| Finding Identifier (ID) | IA-2027-[nn]-F[n] |
| Clause or control | |
| Requirement | |
| Evidence observed | |
| Grade | Major / Minor / Observation / OFI |
| Auditee agreed facts (Y/N) | |
| Root cause | |
| Corrective action, owner, due date | |
| Verified closed by / date | |

## Appendix C: Audit report outline

1. Audit reference, dates, auditors, auditees
2. Objectives, scope, and criteria
3. Summary of conclusions (conformity, nonconformities by grade)
4. Findings with evidence
5. Good practices noted
6. Corrective action plan and deadlines
7. Distribution list and sign-off

## Appendix D: Example first audit (Q1 2027, audit area 1)

| Item | Detail |
| --- | --- |
| Reference | IA-2027-01 |
| Objective | Confirm the ISMS governance framework meets clauses 4 to 6 |
| Likely findings to test | No documented ISMS scope statement; no top-management policy statement; SoA not yet approved (see the gaps listed in the capstone crosswalk) |
| Evidence | Scope statement, signed policy, risk register and methodology, approved SoA, risk treatment plan |
| Expected outcome | Minor nonconformities until the scope statement, policy statement, and SoA approval are in place |
