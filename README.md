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

## Baseline branches

- `main`: original repository baseline.
- `work/p1-legal-gate-2026-12-14`: legal evidence and form registry.
- `work/commercial-mvp-2026-12-14`: UI prototype 0.1.0.
- `work/p2-platform-foundation-2026-12-14`: FastAPI/PostgreSQL platform foundation.
- `work/recovery-hardening-2026-12-19`: isolated recovery, evidence updates and validation tooling.

Do not merge or publish from this branch until all release gates are independently reviewed and approved.

## Evidence and CI

- P2 platform CI: [run 50463195826](https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50463195826) — PASS for the tested foundation scope only.
- Official source extraction/comparison: [run 50463986589](https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50463986589) — check actual run result; do not infer completion while queued/in progress.
- Draft platform PR: [PR #1](https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/pull/1) — not merged; no independent review recorded.

## Data and safety boundary

Use synthetic data only until legal, privacy, security, database isolation, deployment and UAT gates have passed. Do not store passwords, OTP, signing tokens or production credentials in repository files, Issues, Actions artifacts or chat.
