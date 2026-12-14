# Tax Engine Specification — draft only
**Status:** DRAFT_NOT_APPROVED — implementation prohibited until P1 blockers close.

## 1. Scope
First target: withholding and annual PIT finalization for salary/wage income processed by HCSN income-paying organizations. Business income, securities, real estate, non-resident and cross-border modules remain separate scopes and must not be mixed into payroll logic.

## 2. Deterministic calculation
- Use decimal arithmetic (Python Decimal or equivalent fixed-point decimal); never binary float for money or rates.
- Define precision, scale and quantization explicitly.
- Do not round intermediate values unless a verified legal or form rule requires it.
- Rounding mode, point of rounding, and display scale are currently BLOCKED pending official basis and form behavior.
- Inputs are immutable snapshots. Corrections create new input versions.
- Every output records engine_version, rule_set_id, form_version, source_snapshot_hash, calculation_trace_id and timestamp.

## 3. Rule resolution
A rule must resolve uniquely using:
- tax_year
- effective_from/effective_to
- event_date_basis (payment date, tax year, contract date, etc.)
- subject_scope
- income_scope
- residency status
- rule priority and amendment/supersession links

If zero or more than one active rule matches, fail closed:
- RULE_NOT_FOUND
- RULE_AMBIGUOUS
- RULE_CONFLICT
No silent fallback to prior-year rules.

## 4. Proposed calculation pipeline
1. Validate source records and provenance.
2. Determine payment/tax period using approved event-date rule.
3. Classify subject, residency and income type.
4. Identify taxable, exempt and non-taxable components with evidence.
5. Determine mandatory insurance deductions and applicable caps from separate versioned rules.
6. Determine personal and dependent deductions by eligible months.
7. Calculate taxable income.
8. Apply approved monthly withholding or annual progressive schedule as applicable.
9. Apply any separately approved relief/credit rule.
10. Reconcile withholding with payment records and individual schedules.
11. Map output to approved form schema.
12. Emit calculation trace and exception report.

## 5. Fail-closed validation
- Unknown residency, unknown income type, missing payment date, duplicate source payment, missing required evidence, ambiguous dependent ownership, missing applicable rule or unapproved form schema must block finalization.
- No automatic assumption that all allowances are exempt.
- No mixing of tax-year 2026 and 2027 rules.
- NĐ398/NQ43 relief must never be applied to salary/wages unless full text explicitly authorizes that scope.
- NĐ399 is a minimum-wage instrument, not a PIT-rate rule.

## 6. Reconciliation controls
- Sum of person-level income must equal unit totals by tax period and income category.
- Sum of individual withholding must reconcile to withholding ledger and tax payment evidence.
- 05-1/05-2/05-3 totals must reconcile to 05/QTT fields once official schema is mapped.
- Differences must be listed by employee internal ID and source record, not silently netted.
- Detect duplicate payments, duplicate dependent claims, out-of-period payments, and inconsistent contract termination dates.

## 7. Security and audit
- Least privilege and unit-level scoping.
- Encryption at rest and in transit when real data is eventually authorized.
- Mask personal identifiers in logs and exports.
- Immutable audit trail; no hard delete of finalized calculations.
- Synthetic fixtures only in this phase.

## 8. Gate to implementation
No implementation until all CRITICAL blockers close, full legal text review is documented, form schemas are verified, rounding is approved, test vectors are legally validated, and owner approves P2.
