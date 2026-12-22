# P0 WORKFLOW REVIEW — 23/12/2026

**Repository:** https://github.com/ketoannhung221-bot/THUE_TNCN_TT89  
**Branch reviewed:** `work/recovery-hardening-2026-12-19`  
**Purpose:** Giai đoạn 0 — bảo toàn trạng thái; Giai đoạn 1 — xác minh workflow trích xuất nguồn chính thức.  
**Classification:** Evidence review. Không phải thẩm định pháp lý, nghiệm thu độc lập hoặc phê duyệt phát hành.

## 1. Executive result

**P0: BLOCKED_TECHNICAL — INCOMPLETE.** The workflow did not complete the planned legal-source extraction. It reached the configured 90-minute job limit while processing the first 133-page source. A partial artifact was uploaded successfully, but it is not a complete evidence package.

The artifact contains:
- One original PDF: NĐ252 Gazette PDF.
- Native text extraction for all 133 pages, with no empty page text files.
- OCR text and TSV for pages 1–51 only.
- Three intermediate page images for pages 52–54.
- No extracted sources for the remaining eight inputs.
- No final extraction manifest, P0 report or page-comparison outputs.

No legal equivalence, complete source review or signature trust-chain conclusion is made.

## 2. Repository and branch baseline

Repository metadata retrieved from GitHub on 23/12/2026:
- Full name: `ketoannhung221-bot/THUE_TNCN_TT89`.
- Visibility: PUBLIC.
- Default branch: `main`.
- Repository is not archived or disabled.
- Branch list reports `protected=false` for the five branches below; repository rulesets endpoint returned an empty list. The detailed branch-protection endpoint returned 403 to the connected integration, so its full configuration could not be independently read.

| Branch | Current HEAD at review | Protected flag |
|---|---|---|
| `main` | `29cd7b0e0ce300fa2219e2cde37b347e23e0c409` | false |
| `work/p1-legal-gate-2026-12-14` | `3251a4ec4bc72f8e54a12cdabb7e01817e024818` | false |
| `work/commercial-mvp-2026-12-14` | `67bd1907824616b177f04bf765381573142459f1` | false |
| `work/p2-platform-foundation-2026-12-14` | `0e1ac51a0aafc361487b0d7d7d57a66e69e4ca1b` | false |
| `work/recovery-hardening-2026-12-19` | `8b1de9aaffe2306cc84424fbb058b9bc9fd50139` | false |

Commit ancestry checks:
- Recovery is 205 commits ahead of `main`, 0 behind.
- Recovery is 39 commits ahead of P2, 0 behind; merge base is P2 HEAD `0e1ac51a...`.
- P0 run commit `36092111e625e0bb67918928100cc30303bc5478` is an ancestor of current recovery HEAD; recovery is 4 commits ahead, 0 behind that run commit.
- The four commits after the P0 run changed documentation files only; the inspected comparison lists README, project gap analysis, requirement traceability and the master prompt.

**Working tree:** NOT TESTED. The GitHub connector exposes remote refs and commits, not the user's local clone status. No claim is made that a local working tree is clean.

### PR #1

- State: OPEN.
- Draft: true.
- Merged: false; `merged_at` is null.
- Head: P2 branch `0e1ac51a...`.
- Base: MVP branch `67bd1907...`.
- Review submissions: none returned.
- No merge was performed.

## 3. P0 workflow run

**Run:** [50464770786](https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50464770786)  
**Workflow:** Official decree extraction — staged P0  
**Run number:** 12  
**Branch:** `work/recovery-hardening-2026-12-19`  
**Run commit:** `36092111e625e0bb67918928100cc30303bc5478`  
**Run status:** completed  
**Conclusion:** `cancelled`  
**Job:** `p0-extract`, job ID `155712205080`

Timeline (UTC):
- Workflow created: 19/12/2026 08:21:47.
- Extraction command started: 08:22:07.
- Extraction command was cancelled: 09:52:07.
- Job completed: 09:52:15.

The workflow definition sets `timeout-minutes: 90`. The extraction step ran for exactly 90 minutes before the log recorded `The operation was canceled`; cleanup then terminated the Python and Tesseract processes. This is consistent with the configured job timeout. The log does not separately establish a manual cancellation.

Completed steps included runner setup, checkout, dependency installation and toolchain capture. The extraction/OCR step ended with conclusion `cancelled`. The artifact upload step succeeded.

## 4. Artifact integrity and coverage

**Artifact:** `official-decree-p0-50464770786`  
**Artifact ID:** `17303791292`  
**Size:** 3,345,486 bytes  
**GitHub SHA-256:** `8746a03fc0fcf4c969443b44c4e904b1c994978b67a09e23a38075ca80bb078e`  
**Retention expiry:** 19/03/2027  
**Artifact URL:** https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50464770786/artifacts/17303791292

The downloaded ZIP was hashed locally; its SHA-256 exactly matches the GitHub artifact digest above.

### 4.1. Contents

| Evidence item | Actual coverage | Assessment |
|---|---:|---|
| Original PDF | 1 file: NĐ252 Gazette PDF | Partial source set |
| PDF page count | 133 | Confirmed by PDF metadata |
| Native text | 133/133 pages, all non-empty | Extraction exists; accuracy/layout not manually reviewed page-by-page |
| OCR text | 51/133 pages | Incomplete |
| OCR TSV/confidence | 51/133 pages | Incomplete |
| Intermediate PNG | 3 files, pages 52–54 | Unprocessed/interrupted intermediate output |
| Signed NĐ252 PDF | 0 | Not downloaded |
| NĐ253 Gazette PDF/DOCX and signed PDF | 0 | Not downloaded |
| TT89 signed PDF and correction PDF | 0 | Not downloaded |
| QĐ2551 Gazette PDF | 0 | Not downloaded |
| extraction_manifest.json | 0 | Not created |
| P0_REPORT.md | 0 | Not created |
| page_comparison.csv / pair_summary.json | 0 | Not created |

Artifact structure: 240 files; 5,086,612 bytes uncompressed.

The downloaded source PDF is:
- `ND252_GAZETTE_PDF.pdf`
- Size: 1,595,391 bytes.
- SHA-256: `0ae4bf867af790bab3290df5c3b326a1070500c570a7a78f5cf152f1bf4da390`.
- 133 pages.

The PDF first page was visually checked against the official Government Gazette PDF. It displays Nghị định 252/2026/NĐ-CP, dated 30/06/2026. The official PDF viewer reports 133 pages. This visual check confirms the document identity and first-page rendering only; it is not a full visual review of all pages.

Official Gazette source: https://g7.cdnchinhphu.vn/api/download/stream?Url=tm-8mq6BhNw0NbrKRhTDAaHMpvrqWaeHuYm7lW3HNfzTzww8Myg35dDL_fJB4izwaJVtTUJPtqt6_lxqg89MBI0GaS3S7q7Z0so8asAuUrNwCM80lUTBDMvNeS_VyjPTwXMEjMpluSiOrHAy0jQ1Ww~~&file_name=2026_401_252%2f2026%2fN%c4%90-CP.pdf

### 4.2. PDF signature probe

The artifact's `ND252_GAZETTE_PDF_pdfsig.txt` records:
- `NSS_Init failed: security library: bad database.`
- One PDF signature was detected.
- `Signature Validation: Signature is Valid.`
- `Certificate Validation: Certificate issuer is unknown.`
- The signer certificate subject identifies the Government Gazette / Government Office.

Interpretation:
- The tool reported a valid PDF signature cryptographically under its probe.
- Certificate trust was not established because the issuer is unknown in the validation environment.
- Certificate chain, revocation status and trusted timestamp were NOT TESTED.
- This is not a digital-signature acceptance or legal-authenticity conclusion.

## 5. Root cause and rerun decision

The workflow uses a 90-minute job timeout. The Python script:
1. Iterates through the nine declared sources sequentially.
2. Downloads a source.
3. For a PDF, writes native text for each page.
4. OCRs every page using Tesseract at the configured settings.
5. Moves to the next source only after the current source extraction is complete.
6. Writes the extraction manifest and final P0 report after all sources and comparisons have been processed.

The first source is the 133-page NĐ252 Gazette PDF. At the timeout boundary, native text had been extracted for all 133 pages, but OCR had completed only pages 1–51. Consequently, the remaining eight source inputs were not reached. Final manifest/report/comparison files were not written because those outputs are created after the source loop and comparison stage.

**Rerun decision:** Do not rerun the unchanged workflow. The same sequential design and 90-minute timeout would predictably risk another partial run.

Recommended remediation before the next P0 run:
1. Separate immutable source download and hashing from page extraction/OCR.
2. Add resumable source-level and page-range checkpoints; persist a manifest after each source and each chunk.
3. Split long PDFs into reproducible page chunks while preserving the same OCR settings and complete page numbering.
4. Ensure failed/cancelled jobs still upload a machine-readable partial manifest and explicit completion matrix.
5. Add a final aggregation job that verifies no missing/duplicate source or page, then generates page comparisons and P0_REPORT only when prerequisites are complete.
6. Pilot the revised flow on a small page range before processing all official sources.
7. Retain the original artifact; do not overwrite or relabel it as complete.

No code or workflow change was made during this review.

## 6. Source Manifest integrity finding

A proper CSV parse of the current `SOURCE_MANIFEST.csv` found:
- 58 data records.
- 57 unique source IDs.
- `SRC-033` appears twice and is assigned to two different documents:
  - NĐ253/2026/NĐ-CP — Điều 56–57, signed Government PDF.
  - NĐ252/2026/NĐ-CP — Công báo PDF.

Do not silently renumber or overwrite either record. Identify all references to both records, issue unique IDs, record a mapping/change log and add a uniqueness check before closing this finding.

## 7. Current CI and release controls

- Recovery platform CI [50464467872](https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50464467872): completed SUCCESS on commit `6a576f3e56247af704c6e1125d11a9bef180d561`. This is the tested backend foundation scope only, not the current recovery HEAD and not legal/tax acceptance.
- Earlier platform CI [50463195826](https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50463195826): completed SUCCESS on commit `490db960af792348045d402de20abe011c7885df`.
- Current recovery HEAD has no workflow run associated with the exact HEAD SHA from the queried push-event endpoint.
- No independent reviewer has approved PR #1.
- No merge, deployment, release, production-data test or live tax submission was performed.

## 8. Blockers added for tracking

- **BLK-026 — HIGH — LEGAL-EVIDENCE-PIPELINE:** P0 extraction timed out; evidence package covers only part of the first source.
- **BLK-027 — MEDIUM — SOURCE-MANIFEST:** duplicate `SRC-033` creates ambiguous source traceability.

## 9. Gate decision

| Gate | Decision |
|---|---|
| Repository baseline | REMOTE REFS VERIFIED; local working tree NOT TESTED |
| P0 workflow | BLOCKED_TECHNICAL |
| Official-source extraction | INCOMPLETE |
| Page comparison | NOT PERFORMED |
| Signature trust chain/revocation | NOT TESTED |
| Legal review | REQUIRES_HUMAN_REVIEW |
| Tax Engine | Keep `DRAFT_NOT_APPROVED`; do not activate official calculations |
| Production / commercial release | NOT_READY_FOR_RELEASE |

**Final status: INCOMPLETE — NOT ACCEPTED — NOT RELEASED.**