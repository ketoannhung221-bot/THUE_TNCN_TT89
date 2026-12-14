# Data Dictionary — draft, no real personal data
**Status:** DRAFT_NOT_APPROVED. This is a logical data model, not a legal conclusion about every field being mandatory.

| Field | Type | Description | Validation / control | Sensitivity |
|---|---|---|---|---|
| employee_internal_id | string | Internal employee key, not a tax identifier | Unique within unit; immutable source key | Internal |
| tax_code | string | Tax identification number | Format and validity check against official source; do not infer from citizen ID unless legally confirmed | Personal |
| citizen_id | string/null | Citizen identity number, only if required for a verified workflow | Minimize collection; encrypt/mask; never use as primary display key | Highly sensitive |
| residency_status | enum | Resident / non-resident / pending | Require evidence and applicable legal rule; no default | Personal |
| contract_type | enum | Labor contract / civil contract / other / unknown | Evidence from contract and legal classification | Personal |
| contract_start_date | date/null | Effective date of contract | Must not be after end date | Internal |
| contract_end_date | date/null | End date | If payment after termination, apply separate classification check | Internal |
| payment_date | date | Actual date paid/credited | Required; controls tax period where applicable | Financial |
| tax_year | integer | Tax year to which income belongs | 2026 or 2027 ruleset; determine by legal event-date rule | Financial |
| income_type | enum | Salary/wage/other | Controlled taxonomy mapped to legal provision | Financial |
| gross_income_vnd | decimal(20,2) | Gross income before deductions | Non-negative; Decimal only | Financial |
| taxable_income_vnd | decimal(20,2) | Taxable income after statutory exclusions | Derived with trace; not user-entered as trusted value | Financial |
| exempt_income_vnd | decimal(20,2) | Income excluded/exempt under a verified rule | Requires source rule and evidence | Financial |
| mandatory_insurance_vnd | decimal(20,2) | Employee mandatory insurance deduction | Separate insurance type, contribution base, cap and period | Financial |
| personal_deduction_vnd | decimal(20,2) | Personal allowance | Rule-version dependent | Financial |
| dependent_deduction_vnd | decimal(20,2) | Dependent allowance | Link to dependent record and effective months | Financial |
| dependent_id | string | Internal dependent record key | Unique per person; dedup across taxpayers subject to legal rule | Highly sensitive |
| withholding_tax_vnd | decimal(20,2) | PIT withheld at source | Reconcile with withholding certificates and payroll ledger | Financial |
| source_document_id | string | Evidence document reference | Immutable document hash/path; access controlled | Internal |
| source_system | enum | Payroll / bank / accounting / tax portal / manual | Record import provenance | Internal |
| imported_at | datetime | Import timestamp | UTC timestamp; immutable | Audit |
| rule_set_id | string | Versioned legal rule set | Must resolve to one unique effective rule | Audit |
| calculation_trace_id | string | Calculation execution trace | Immutable; links input snapshot, rules and output | Audit |

## Data governance
- Use synthetic fixtures only until owner approves a lawful processing basis and secure environment.
- Do not store full citizen ID unless necessary; mask in UI/logs.
- Separate employee master, payment transactions, dependent evidence, withholding evidence and calculation outputs.
- Record provenance and file hashes for imported source data.
- No destructive overwrite; corrections create a new version and retain prior snapshot.
- Enforce unit-level access and least privilege before any multi-unit deployment.
