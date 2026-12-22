# REQUIREMENT TRACEABILITY MATRIX — 19/12/2026

**Scope:** source review of the recovery branch and its predecessor UI/P1/P2 branches.  
**Meaning:** `IMPLEMENTED` means code or project artifact exists; it does not mean independently accepted or production-ready. `CI PASS` means the named automated tests passed on the stated commit only.

| ID | Requirement | UI / Apps Script evidence | Backend / data evidence | Test evidence | Status | Remaining work |
|---|---|---|---|---|---|---|
| RT-001 | Dashboard and navigation | Seven preview modules; localStorage only | No API composition | MVP static checks | PREVIEW ONLY | Runtime browser test, auth, API integration, E2E |
| RT-002 | Person/employee profiles | Add/edit synthetic profile by internal ID | No Person/Employee domain model or CRUD API | Static JS check only | PARTIAL | Server-side model, versioning, validation, data minimization |
| RT-003 | Taxpayer registration and authorization | Not implemented | No TaxpayerRegistration/Authorization model | No test | NOT IMPLEMENTED | TT90 forms/workflows, authorization evidence, processing status |
| RT-004 | Dependent registry and allowance history | Not implemented | No Dependent model | No test | NOT IMPLEMENTED | TT87/TT90 rules, dependent evidence, eligibility periods, privacy controls |
| RT-005 | Actual payment intake | Demo form saves to localStorage | XLSX import endpoint with strict headers, Decimal parsing, file/row hashes, staging | Import unit tests in P2 CI | IMPLEMENTED — STAGING ONLY | UI integration, approved template, source-system mapping, file custody |
| RT-006 | Source evidence/file management | Demo source text field only | File bytes not retained; no encrypted object storage | No malware/storage test | NOT IMPLEMENTED | Secure object storage, scanning, retention, immutable link/provenance |
| RT-007 | Withholding controls | User-entered withholding; no computation | Stores gross and withholding from import only | Parser and reconciliation tests | PARTIAL | Rule-based calculation after Legal Gate, source validation, exceptions |
| RT-008 | Payment-to-ledger reconciliation | No integrated backend screen | Matching by employee/date/type/ref and amounts; ambiguous duplicates now fail closed | Reconciliation tests, new ambiguity tests on recovery branch CI | IMPLEMENTED — FOUNDATION | Independent expected-result review, full duplicate/adversarial matrix, source evidence |
| RT-009 | Maker-checker approval | No UI workflow | Import uploader cannot approve own batch; reviewer/admin decision | No full API authorization matrix | PARTIAL | UI workflow, approval comments/evidence, all role/tenant tests |
| RT-010 | Tax Engine / legal rule resolution | Not implemented | No production engine; specification is draft only | Test vectors NOT RUN | NOT IMPLEMENTED | Close legal/form gates, Decimal engine, versioned rules, approved golden tests |
| RT-011 | Official form schemas 05/KK, 05/QTT and annexes | Displays form names/checklists only | No authoritative FormField/Mapping tables | No schema tests | BLOCKED | Resolve catalog conflicts, lock versioned field schema and cross-form validation |
| RT-012 | XML import/export and round-trip | CSV demo only | No XML serializer or schema | No HTKK/XML test | NOT IMPLEMENTED | Obtain official schema/observed golden files, validate against HTKK 5.8.7 |
| RT-013 | eTax/eForm/VNeID live workflow | Not implemented | No external filing integration | NOT TESTED | NOT IMPLEMENTED | Safe authorized account session, synthetic fixtures, stop before signing/submitting |
| RT-014 | Unit / tenant RBAC | UI nav only | Google OIDC validation, membership roles and PostgreSQL RLS policies | One RLS smoke test in CI | IMPLEMENTED — LIMITED | Frontend auth integration, adversarial read/write per role, independent security review |
| RT-015 | Audit trail | No audit UI | Append-only hash-chained events, update/delete trigger in DB | CI migration/RLS/Pytest; no tamper test suite | PARTIAL | External immutable backup, full integrity tests, operational access controls |
| RT-016 | CSV export safety | Demo CSV with formula-prefix neutralization | Backend CSV export with formula-prefix neutralization | Unit check | IMPLEMENTED — LIMITED | Browser/runtime test, data authorization and export audit controls |
| RT-017 | Privacy and personal-data compliance | Demo warns not to input real data | No privacy inventory/DPA/DPIA/retention/subject-right workflow | NOT PERFORMED | BLOCKED | Review Law91/NĐ356/NĐ330, role map, data processing impact and independent sign-off |
| RT-018 | Security engineering | No security control proof on UI | OIDC, RLS, restricted dev DB role, import validation | CI only; no pentest | PARTIAL | Threat model, SAST/DAST/SCA, secrets/KMS, MFA, CSRF/CORS, pen test |
| RT-019 | Backup, restore and DR | Not applicable | No production backup configuration/evidence | NOT TESTED | NOT IMPLEMENTED | Managed backups, restore drill, RTO/RPO, DR and monitoring |
| RT-020 | Production deployment | Apps Script deployment guide only; no deployment ID/URL | Docker Compose development setup | Config validation in CI only | NOT DEPLOYED | Provision staging/production, secrets, domain/TLS, smoke and rollback |
| RT-021 | Monitoring/operations | None | Health/live and health/ready endpoints | No alert/monitoring test | PARTIAL | Logs, metrics, traces, alerting, incident response and SLO |
| RT-022 | Independent QA / UAT | None recorded | No independent reviewer | NOT PERFORMED | NOT ACCEPTED | Separate legal/tax, security, technical and unit UAT sign-offs |
| RT-023 | Release packaging / provenance | No commercial package | CI artifacts for preview only; no production release | No full SBOM/provenance/restore test | NOT ACCEPTED | Signed release manifest, checksums, SBOM, license review, rollback, approval |

## CI evidence boundaries

- Backend P2 baseline CI run: https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50463195826 — passed the foundation tests on commit `490db960...`.
- Backend recovery CI run: https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50464467872 — passed migration, Compose config, RLS smoke, Ruff and pytest on commit `6a576f3e...`, including the reconciliation ambiguity tests added immediately before that commit.
- P0 official source extraction/comparison: https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50464770786 — `completed / cancelled` at the configured 90-minute job limit. Partial artifact retained; only NĐ252 Gazette PDF was processed (native text 133/133 pages, OCR 51/133 pages); eight other declared source inputs were not reached; page comparison and final extraction manifest were not generated. Details: [P0_RUN_REVIEW_2026-12-23.md](P0_RUN_REVIEW_2026-12-23.md).

## Acceptance interpretation

No tax calculation, official forms, XML, live eTax/VNeID, privacy assessment, production deployment, restore test or independent review may be treated as PASS from the available evidence. The project remains `INCOMPLETE / NOT ACCEPTED / NOT RELEASED`.
