# ISO/IEC 27001:2022 ISMS Artifacts

Two documents that close gaps in the capstone's International Organization for Standardization (ISO) 27001 coverage. Both describe a simulated organization (Star Insurance Company).

| File | What it is | ISO 27001 reference |
| --- | --- | --- |
| [`statement_of_applicability.md`](statement_of_applicability.md) | All 93 Annex A controls with applicability, justification, status, owner, and linked risk | Clause 6.1.3 d) |
| [`statement_of_applicability.csv`](statement_of_applicability.csv) | Same Statement of Applicability (SoA) in a filterable format | Clause 6.1.3 d) |
| [`internal_audit_program.md`](internal_audit_program.md) | Risk-based audit schedule, roles and independence, process, finding grades, checklists, templates | Clause 9.2 |

## SoA at a glance

| Status | Controls |
| --- | ---: |
| Implemented | 33 |
| Partially implemented | 29 |
| Inherited (AWS) | 5 |
| Planned (gap) | 20 |
| Not applicable | 6 |
| **Total** | **93** |

## How the SoA was built

1. All 93 control IDs and names were checked against a published list of International Organization for Standardization/International Electrotechnical Commission (ISO/IEC) 27001:2022 Annex A.
2. Each control was tested against the [risk register](../01-capstone-security-assessment/risk_register.csv); the `Linked Risk` column shows the match.
3. Status comes from what the capstone documents. Controls the capstone never addressed are marked Planned, not Implemented.
4. Six development-related controls are excluded because Star runs vendor platforms.

## Limits

- Statuses are not verified evidence. An auditor would test each one using the checklists in the audit program.
- The SoA excerpt in the System Security Plan (NIST) and this SoA (ISO) are separate documents with different control sets.
- ISO 27001 certification needs an accredited certification body.
