# Platform foundation — phase 0.2

## Scope
Secure workflow/data foundation while preserving the 0.1.0 UI baseline. No tax engine, tax-law rule execution, official form mapping, XML generation or eTax submission.

## Components
- FastAPI REST API with Google OIDC ID-token verification.
- PostgreSQL persistence and explicit unit membership checks on unit-scoped resources.
- UNIT_ADMIN, ACCOUNTANT, REVIEWER and VIEWER roles.
- Excel staging with exact header validation, formula rejection, size/row caps, Decimal validation and SHA-256 provenance.
- Maker-checker approval; uploader cannot approve own batch.\n- Source-to-ledger reconciliation with exact matches, amount mismatches, source-only rows and ledger-only rows.
- CSV export with spreadsheet formula neutralization.
- Append-only audit events with per-unit hash chain and DB mutation-denial trigger.
- Docker Compose local environment.

## Data minimization
No citizen ID, dependent records, tax calculations or legal classifications are introduced. employee_internal_id is a unit-local key. File bytes are not retained in this phase.

## Remaining hard gates
Independent review of auth, authorization and tenant isolation; database grants and managed secrets; encrypted object storage, malware scanning and retention policy; migration runner and tested backup/restore; approval of import template by data owner; API integration with front-end; browser security review; end-to-end QA; Google OAuth configuration and deployment. Legal Gate and form schema sign-off remain separate and OPEN.
