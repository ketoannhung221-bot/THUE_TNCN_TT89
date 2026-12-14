# MVP architecture

## Implemented slice
- UI: Google Apps Script HTML Service.
- Entry: Code.gs doGet/include.
- Client data: browser localStorage, synthetic-only.
- Integrations: none.
- Deployment target: Apps Script Web App, owner-only first preview.
- Google Sites: manual container page embedding/linking the Web App URL.

## Target architecture — not implemented
- Frontend: responsive web client over HTTPS.
- API: Python FastAPI with schema validation and versioned endpoints.
- Database: PostgreSQL with tenant/unit isolation and immutable transaction snapshots.
- Workflow: self-hosted n8n for approvals/notifications; secrets in managed secret store.
- Identity: Google Workspace OAuth/OIDC; enforce least privilege and unit scopes.
- Files: encrypted object storage and retention policy.
- Audit: append-only event records, trace IDs, source hashes and export logs.
- Tax engine: deterministic versioned rules only after Legal Gate closure and independent validation.
- Official forms/XML: only after current official field schema verification.

## Trust boundaries
Browser input is untrusted. Apps Script serves UI only in this MVP. No privileged tax operation exists. No real personal data is accepted.
