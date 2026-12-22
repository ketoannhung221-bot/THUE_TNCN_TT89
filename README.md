# THUE_TNCN_TT89 — THUE_TNCN_HCSN

**Recovery status:** INCOMPLETE — NOT ACCEPTED — NOT RELEASED  
**Audit date:** 19/12/2026  
**Active recovery branch:** `work/recovery-hardening-2026-12-19`

## Important release notice

This repository contains research artifacts, a UI preview and a platform foundation. It is not currently approved for real taxpayer data, official tax calculations, form generation, XML submission, eTax/VNeID filing or commercial release.

## Current project documents

1. [Project gap analysis and release gate report](THUE_TNCN_HCSN_2026_P1/audit/PROJECT_GAP_ANALYSIS_2026-12-19.md)
2. [Daily legal/source update](THUE_TNCN_HCSN_2026_P1/audit/UPDATE_2026-12-19.md)
3. [Evidence Source Manifest](THUE_TNCN_HCSN_2026_P1/audit/SOURCE_MANIFEST.csv)
4. [Blocker Register](THUE_TNCN_HCSN_2026_P1/audit/BLOCKER_REGISTER.csv)
5. [Article coverage matrix for NĐ252/NĐ253](THUE_TNCN_HCSN_2026_P1/audit/ARTICLE_COVERAGE_STATUS_2026-12-14.csv)
6. [Decision Log](THUE_TNCN_HCSN_2026_P1/decisions/DECISION_LOG.md)
7. [Master autonomous recovery and release prompt](THUE_TNCN_HCSN_2026_P1/prompts/MASTER_PROMPT_AUTONOMOUS_RECOVERY_RELEASE_2026-12-19.md)
8. [Requirement traceability matrix](THUE_TNCN_HCSN_2026_P1/audit/REQUIREMENT_TRACEABILITY_2026-12-19.md)
9. [P0 workflow post-run forensic review — 23/12/2026](THUE_TNCN_HCSN_2026_P1/audit/P0_RUN_REVIEW_2026-12-23.md)

## Baseline branches

- `main`: original repository baseline.
- `work/p1-legal-gate-2026-12-14`: legal evidence and form registry.
- `work/commercial-mvp-2026-12-14`: UI prototype 0.1.0.
- `work/p2-platform-foundation-2026-12-14`: FastAPI/PostgreSQL platform foundation.
- `work/recovery-hardening-2026-12-19`: isolated recovery, evidence updates and validation tooling.

Do not merge or publish from this branch until all release gates are independently reviewed and approved.

## Evidence and CI

**Latest recorded blocker count:** 27 (includes BLK-026 P0 extraction pipeline and BLK-027 duplicate source ID).

- P2 baseline CI: [run 50463195826](https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50463195826) — PASS for the tested foundation scope only.
- P2 recovery CI: [run 50464467872](https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50464467872) — PASS on commit `6a576f3e...`; migration, Compose, RLS smoke, Ruff and pytest only.
- Official source extraction/comparison: [run 50464770786](https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50464770786) — completed with conclusion `cancelled` at the 90-minute job limit. A partial artifact exists; it contains only NĐ252 Gazette PDF, native text 133/133 pages and OCR 51/133 pages. No page-pair comparison or complete P0 manifest. [Artifact](https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50464770786/artifacts/17303791292).
- P0 post-run forensic review: [P0_RUN_REVIEW_2026-12-23.md](THUE_TNCN_HCSN_2026_P1/audit/P0_RUN_REVIEW_2026-12-23.md).
- Draft platform PR: [PR #1](https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/pull/1) — not merged; no independent review recorded.

## Data and safety boundary

Use synthetic data only until legal, privacy, security, database isolation, deployment and UAT gates have passed. Do not store passwords, OTP, signing tokens or production credentials in repository files, Issues, Actions artifacts or chat.
