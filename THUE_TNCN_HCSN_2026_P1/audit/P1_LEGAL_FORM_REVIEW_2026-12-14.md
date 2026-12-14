# P1 Legal & Form Review — 14/12/2026

**Repository:** ketoannhung221-bot/THUE_TNCN_TT89  
**Working branch:** `work/p1-legal-gate-2026-12-14`  
**Scope:** legal and form blockers only. Existing technical artifacts are retained; no engine code or production data changed.

## 1. Executive status

- **Annual 2026 PIT finalization deadline for income-paying organizations: CONFIRMED — 31/03/2027.**
- **P1 remains BLOCKED / IN PROGRESS.** Confirmation of this deadline does not close the broader legal-text, form-schema, rounding, or independent-review gates.
- No production ruleset, tax engine, XML export, or eTax submission is approved by this review.

## 2. Six requested instruments — evidence actually reviewed

| Instrument | Official source / evidence inspected | Result of this review | Status |
|---|---|---|---|
| Law 109/2025/QH15 | Government legal database and Cong Bao record; full 15-page text extracted from a Government-hosted PDF under the duthaovbpl archive; signed Cong Bao PDF/DOCX link identified but binary compare unavailable | Articles 1–29 reviewed from the Government-hosted full-text copy. Salary/wage provisions: Articles 8–11; progressive schedule Article 9; personal/dependent deduction Article 10; tax-year application Article 29(2). Because the extracted copy is under the duthaovbpl path, exact byte/text comparison against the signed Cong Bao copy remains required. | TEXT REVIEWED — SIGNED COPY DIFF PENDING |
| Law 09/2026/QH16 | Government legal database record and complete signed 2-page PDF; both pages visually inspected | Article 1 amends Clause 1 Article 7 of Law 109 by making the business-income non-taxable revenue threshold subject to Government determination. Article 5(2) makes Articles 1–3 effective from 01/01/2026. Articles 2–3 amend VAT and CIT provisions, not salary/wage PIT. This does not establish any change to the salary progressive schedule or personal deductions. | TEXT REVIEWED — LIMITED SCOPE |
| Decree 253/2026/NĐ-CP | Government legal database record and signed 61-page PDF link; official Government publication reproducing Article 51 inspected | Article 51(1) states that income-paying organizations/individuals and resident individuals with salary/wage income are responsible for annual finalization, subject to the individual-specific exceptions in the provision. Full 61-page decree not yet reviewed article-by-article. | PARTIAL |
| Decree 252/2026/NĐ-CP | Government legal database record and signed 133-page PDF; page 21 of signed PDF directly inspected; official Government guidance on filing deadlines cross-checked | Article 10(5)(a): tax-finalization return deadline is the last day of the third month from the end of the finalization period. Article 10(5)(c) separately sets the fourth-month deadline for individuals directly finalizing salary/wage PIT. Full 133-page decree not yet reviewed article-by-article. | DEADLINE PROVISION VERIFIED; FULL TEXT PARTIAL |
| Circular 87/2026/TT-BTC | Government legal database record and complete signed 6-page PDF; all six pages visually inspected | Articles 1–6 reviewed. Article 3 sets the dependent's average monthly income threshold at no more than VND 3 million from all income sources; Article 4 details supporting documents for children, spouses, parents and other dependents, records retention by income payers and use of connected national databases; Article 6 makes the circular effective 01/07/2026 and applies salary/wage and business income of resident individuals from tax year 2026. | FULL TEXT REVIEWED |
| Circular 89/2026/TT-BTC | Government legal database record; official Government explanatory article based on Tax Department Official Letter 5746/CT-CS; official GDT HTKK notice 29/11/2026 | Official explanation confirms monthly filing was abolished for 05/KK-TNCN and 02/KK-TNCN. GDT notice confirms HTKK 5.8.6 supports 05/QTT-TNCN from 28/11/2026. Neither source proves all annex field schemas or eTax deployment. Signed circular, full appendices and Decision 2551 correction still require line-by-line review. | PARTIAL |

### Circular 87 — complete six-page text review

The signed six-page Circular 87/2026/TT-BTC was inspected page-by-page. The instrument's scope is limited to: (i) the income threshold for identifying dependents; (ii) supporting documents for dependent deductions; and (iii) PIT on transfer of derivative securities. Key controls for this project are:
- Article 3: average monthly income across all income sources of the dependent must not exceed VND 3 million.
- Article 4: documentary requirements differ by dependent relationship; Article 4(8) requires income-paying organizations/individuals to retain sufficient supporting documents; Article 4(9) provides for tax authorities to exploit data from the National Public Service Portal and national/specialized databases, with taxpayer documents required where data cannot be retrieved.
- Article 6(1): effective 01/07/2026; provisions concerning resident individuals' business and salary/wage income apply from tax year 2026.
- Article 6(2): replaces Circular 111/2013/TT-BTC and the cited PIT guidance provisions. Do not use Circular 111/2013 as the controlling source for 2026.

Official signed PDF: https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/87-btc.signed.pdf

### Law 109 — full-text review findings for salary/wage scope

The 15-page Government-hosted text was read from Article 1 through Article 29. The relevant salary/wage provisions are:
- Article 3(2): salary, wages, remuneration, cash/non-cash benefits and other income categories are included, subject to statutory exclusions.
- Article 8: resident salary/wage PIT is calculated on taxable income after statutory insurance/pension contributions and deductions under Articles 10 and 11; income is recognized when paid/received.
- Article 9: five progressive brackets — annual taxable-income bands up to VND 120m, 360m, 720m, 1,200m and above VND 1,200m; rates 5%, 10%, 20%, 30%, 35%.
- Article 10(1): personal deduction VND 15.5m/month (VND 186m/year); dependent deduction VND 6.2m/month. Article 10(3)-(4) sets the one-taxpayer-per-dependent principle and dependent categories.
- Article 11: charitable/humanitarian contributions and health/education expenses may be deducted subject to Government detail, invoice/document requirements and no duplicate funding.
- Article 29(1)-(3): effective 01/07/2026; resident salary/wage income provisions apply from tax year 2026; the prior PIT Law 04/2007 provisions on resident business and salary/wage income cease from tax year 2026.

**Source qualification:** the full text was extracted from a Government-hosted PDF at `datafiles.chinhphu.vn/cpp/files/duthaovbpl/2026/Thang3/5.-luat-thue-thu-nhap-ca-nhan-so-109.pdf`. The official Cong Bao record confirms promulgation metadata and links a signed DOCX/PDF, but the download stream did not yield a readable signed file in this pass. Therefore, use the text findings for provisional mapping only; keep BLK-001 PARTIAL_VERIFIED until the signed copy is compared.

Official records:
- Cong Bao record and signed-file links: https://congbao.chinhphu.vn/van-ban/luat-so-109-2025-qh15-468671.htm
- Government-hosted full-text copy: https://datafiles.chinhphu.vn/cpp/files/duthaovbpl/2026/Thang3/5.-luat-thue-thu-nhap-ca-nhan-so-109.pdf

## 3. Confirmed annual filing deadline — organization paying income

**Legal chain:**

1. Decree 253/2026/NĐ-CP, Article 51(1): income-paying organizations/individuals have annual PIT finalization responsibility, subject to the provision's exceptions for individuals.
2. Decree 252/2026/NĐ-CP, Article 10(5)(a): tax-finalization returns are due no later than the last day of the third month from the end of the finalization period.
3. For the project's calendar-year 2026 finalization period ending 31/12/2026, the third month after the period end closes on 31/03/2027. This date calculation applies the general deadline rule in Article 10(5)(a); it does not rely on an unverified article reference.
4. Article 10(5)(c) is a separate fourth-month rule for individuals directly finalizing salary/wage PIT; it does not replace the organization deadline.

**Production calendar value:** `2027-03-31`  
**Status:** `VERIFIED_FROM_ARTICLE_10_5_A_AND_DECREE_253_ARTICLE_51_1`  
**Calendar note:** 31/03/2027 is Wednesday; no weekend adjustment applies to this date.

Official sources:
- Signed Decree 252 PDF: https://xdcs.cdnchinhphu.vn/446259493575335936/2026/7/15/252-ndcp-signed-17841052430171897600672.pdf
- Government legal database — Decree 252: https://vanban.chinhphu.vn/?classid=1&docid=218690&pageid=27160&typegroupid=4
- Government publication reproducing Decree 253 Article 51: https://xaydungchinhsach.chinhphu.vn/quy-dinh-quyet-toan-thue-thu-nhap-ca-nhan-119260703162819669.htm
- Government publication reproducing Decree 252 Article 10: https://xaydungchinhsach.chinhphu.vn/quy-dinh-thoi-han-nop-ho-so-khai-thue-119260703120801722.htm

## 4. Law 09/2026/QH16 — impact boundary

The signed two-page Law 09 was inspected in full:
- Article 1 amends Clause 1 Article 7 of Law 109: resident individuals conducting production/business are not liable to PIT where annual revenue is at or below a Government-determined threshold.
- Article 2 amends a VAT provision.
- Article 3 adds a CIT exemption provision.
- Article 5(2) makes Articles 1, 2 and 3 effective from 01/01/2026.

For this project's salary/wage calculation scope, the operative amendment in Article 1 is business-income related. It must not be used to alter salary progressive brackets, salary deductions, or withholding rules. The Law 109 salary provisions and any cross-references still require full mapping.

Official signed PDF: https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/5/09-qh.signed.pdf

## 5. Form findings — confirmed versus not confirmed

### Confirmed from official Government / GDT publications
- The annual organization return is 05/QTT-TNCN; the project's existing official TTHC evidence also lists 05-1/BK-QTT-TNCN, 05-2/BK-QTT-TNCN and 05-3/BK-QTT-TNCN. This confirms form identities/purposes only, not field-level schema.
- GDT notice dated 29/11/2026 states HTKK 5.8.6 supports 05/QTT-TNCN under TT89 and that, from 28/11/2026, organizations use HTKK 5.8.6 for the upgrade-related return.
- Government's official explanation of TT89 states the monthly filing period was abolished for both 05/KK-TNCN (income-paying organizations/individuals) and 02/KK-TNCN (individuals filing directly).

### Not confirmed — do not implement from inference
- Complete field names/codes, data types, maximum lengths, decimal precision, mandatory/conditional status.
- Full relationship and control totals between 05/QTT and 05-1/05-2/05-3.
- Exact 05/KK quarterly form structure and any related annexes.
- Exact date/version when all three annual appendices became available in HTKK and each eTax channel.
- XML schema, upload validation, amendment mapping and rounding behavior.
- Whether Decision 2551 changes any salary/wage finalization annex. Current GDT summary does not identify 05/QTT or its three appendices; signed correction must still be compared.

Official evidence:
- TT89 Government explanation (12/08/2026): https://xaydungchinhsach.chinhphu.vn/noi-dung-moi-tai-thong-tu-89-2026-tt-btc-giam-thu-tuc-rut-ngan-thoi-gian-tao-thuan-loi-cho-nguoi-nop-thue-119260812152419765.htm
- GDT HTKK 5.8.6 notice (29/11/2026): https://www.gdt.gov.vn/wps/wcm/connect/gdt%2Bcontent/sa_gdt/htkk/info_sup_declare/d26a7bdf-eb55-48eb-9974-76c575cf6fad
- Official TTHC 1.008309: https://dichvucong.gdt.gov.vn/tthc/homelogin/chi-tiet-tthc?maTTHC=1.008309
- TT89 official legal record: https://vanban.chinhphu.vn/?classid=1&docid=218974&orggroupid=4&pageid=27160

## 6. Blocker disposition

| Blocker | Disposition after this pass |
|---|---|
| BLK-001 Law 109 full-text mapping | OPEN — not fully read |
| BLK-002 Law 09 amendment mapping | PARTIAL_VERIFIED — complete 2-page act read; impact boundary recorded |
| BLK-004 Decrees 252/253 | PARTIAL_VERIFIED — deadline chain confirmed; full decrees remain open |
| BLK-005 Circulars 87/89 and QĐ2551 | PARTIAL_VERIFIED — TT89 filing-period and HTKK facts confirmed; full text/correction comparison open; TT87 open |
| BLK-006 05/QTT annex field schemas | OPEN — no schema fabricated |
| BLK-007 all-form rollout date | PARTIAL_VERIFIED — main 05/QTT HTKK milestone only |
| BLK-008 05/KK-TNCN | PARTIAL_VERIFIED — monthly filing abolished; form structure and remaining period(s) not verified |
| BLK-009 rounding policy | OPEN |
| BLK-010 independent reviewer | OPEN |

## 7. Next required evidence

1. Obtain machine-readable or inspectable official full texts for Law 109, Decree 253, Circular 87 and Circular 89, including every annex.
2. Compare the signed Circular 89 annexes against Decision 2551/QĐ-BTC and current HTKK/eTax outputs.
3. Capture all four annual form schemas and the 05/KK schema from official annexes/current GDT application, including field-level validation and cross-form reconciliations.
4. Determine rounding/precision only from a controlling legal provision or authoritative official form/application behavior.
5. Obtain independent legal and tax QA sign-off.

**Gate decision:** P1 remains BLOCKED / IN PROGRESS. Only the 31/03/2027 organization deadline is now verified. No P2 engine implementation is authorized by this review.
