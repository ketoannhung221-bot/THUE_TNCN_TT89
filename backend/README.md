# Platform foundation API 0.2.0

FastAPI and PostgreSQL workflow foundation. Includes Google ID-token verification, unit-scoped membership checks, staged Excel import, maker-checker approval, CSV export and append-only audit events. There is no tax engine, legal rule engine, official form mapping, XML generation or eTax integration.

## Local start
1. Copy .env.example to .env and set a Google OAuth Web Client ID.
2. Set a non-default POSTGRES_PASSWORD for the local database administrator. The Compose file creates a restricted tncn_app role with a fixed local-only password; do not reuse this development setup for a shared or production deployment.
3. Run docker compose up --build.
4. Open http://localhost:8000/docs after an administrator provisions a unit, Google subject user and memberships.

## Excel staging template
Exact first-row headers:
payment_date, employee_internal_id, income_type, gross_income_vnd, withholding_tax_vnd, source_document_ref

Only .xlsx, maximum 10 MiB and 10,000 non-empty rows. Formula cells are rejected. Amounts use Decimal and must be finite and non-negative. Import remains staged until a different REVIEWER or UNIT_ADMIN approves it. The reconciliation endpoint accepts an independently prepared workbook with the same technical headers and reports exact matches, amount mismatches, source-only rows and ledger-only rows; it does not calculate tax. File bytes are not retained; SHA-256, file name and row provenance are recorded.

## Identity and authorization
Google ID token signature is verified against Google's JWKS, audience and issuer. Email must be verified. Users must be provisioned in the users table; unit membership is required for each unit-scoped endpoint. PostgreSQL RLS provides a second isolation layer. The Compose API connects as a non-owner, NOBYPASSRLS role with only required table grants. Roles: UNIT_ADMIN, ACCOUNTANT, REVIEWER, VIEWER. There is no self-registration or privilege escalation endpoint.

## API endpoints\n- POST /v1/units/{unit_id}/imports/payments — stage Excel workbook.\n- POST /v1/units/{unit_id}/imports/{batch_id}/decision?decision=APPROVE|REJECT — maker-checker decision.\n- POST /v1/units/{unit_id}/reconciliation/payments — compare an external source workbook against approved ledger rows.\n- GET /v1/units/{unit_id}/payments/export.csv — CSV export.\n- GET /v1/units/{unit_id}/audit — audit records (UNIT_ADMIN or REVIEWER).\n\n## Audit
Events are hash-chained per unit and protected against UPDATE/DELETE by a database trigger. Production must use a non-owner database role without UPDATE/DELETE/DDL grants on audit tables. Do not run the API as the migration owner or a BYPASSRLS role. Hash chaining is tamper-evident, not a substitute for external immutable backups.

## Security boundary
HTTPS, managed secrets, OAuth consent configuration, rate limiting, backups, key rotation, retention and privacy review are required before production. Do not enter real personal data in the development deployment.
