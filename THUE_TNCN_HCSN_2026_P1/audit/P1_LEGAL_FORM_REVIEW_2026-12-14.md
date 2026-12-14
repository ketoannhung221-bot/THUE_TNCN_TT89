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


---

## 8. P1.1 incremental evidence review — 14/12/2026

This section records only evidence inspected in this continuation. It does not replace the earlier limitations above.

### 8.1 Decree 252/2026/NĐ-CP — signed PDF pages 21–23 inspected

Official Government legal database metadata confirms instrument 252/2026/NĐ-CP, issued 30/06/2026, effective 01/07/2026, signed by the Deputy Prime Minister Nguyễn Văn Thắng. The attached signed PDF is 133 pages.

Direct page inspection:
- PDF printed page 21: Article 10(1)–(6). Clause 5(a) sets the annual tax-finalization filing deadline as the last day of the third month from the end of the tax-finalization period. Clause 5(c) separately sets the last day of the fourth month for an individual's direct salary/wage PIT finalization. Clause 5(b) covers specified restructuring/cessation events with a 45-day rule.
- PDF printed page 22: continuation of Article 10(6) and Articles 10(7)–(10); Article 11 begins.
- PDF printed page 23: Article 11(1)–(8), cases not required to submit tax returns, including specified exempt-income cases, no-withholding months/quarters in the described circumstances, and cases where the organization did not pay salary/wages. These exceptions require case-specific application; do not infer that every zero-payment quarter is exempt without checking the full clause conditions.

**Deadline disposition:** keep organization annual 2026 finalization date at 31/03/2027. The finalization period ends 31/12/2026; Article 10(5)(a) supplies the third-month rule. Do not substitute the fourth-month deadline in Article 10(5)(c), which is for individuals directly finalizing salary/wage PIT.

**Scope limitation:** only PDF pages 21–23 were directly inspected in this continuation; the complete 133-page decree, its remaining articles and any appendices have not been read end-to-end. Status remains VERIFIED_PARTIAL.

Official source:
- Legal database: https://vanban.chinhphu.vn/?classid=1&docid=218690&pageid=27160&typegroupid=4
- Signed PDF: https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/252-ndcp.signed.pdf

### 8.2 Decree 253/2026/NĐ-CP — responsibility and settlement rule

Official Government legal database confirms issue date 30/06/2026 and effective date 01/07/2026; attached signed PDF has 61 pages.

Article 51(1)–(4) was cross-checked against the official Government publication dated 04/07/2026:
- Organizations/individuals paying income and resident individuals receiving salary/wage income are responsible for annual finalization, subject to the exceptions stated in Article 51(1).
- Article 51(2) sets the cases where an individual may authorize the income payer to finalize, including qualifying employment at one payer and the described secondary income subject to 10% withholding.
- Article 51(3) requires the individual to finalize directly where they request specified reductions (including Articles 49 reductions) or tax reduction under Article 40.
- Article 51(4) refers the dossier, procedure and authorization to tax-administration law.

**Scope limitation:** the complete 61-page decree and all annexes have not been read end-to-end. Other substantive provisions (income classification, taxable/exempt items, payment timing, withholding, dependent and insurance deductions) remain open for article-by-article review. Status remains VERIFIED_PARTIAL.

Official source:
- Legal database and signed PDF: https://vanban.chinhphu.vn/?docid=218684&orggroupid=2&pageid=27160
- Government publication of Article 51: https://xaydungchinhsach.chinhphu.vn/quy-dinh-quyet-toan-thue-thu-nhap-ca-nhan-119260703162819669.htm

### 8.3 Circular 89/2026/TT-BTC and forms — additional official HTKK evidence

The signed Circular 89 is listed by the Government legal database as issued 30/06/2026, effective 01/07/2026, with a signed PDF attachment. The PDF and its complete appendices were not readable in this pass. Decision 2551/QĐ-BTC is listed in the Official Gazette as issued/effective 15/09/2026, but its signed correction text was not available for line-by-line comparison in this pass.

An official Tax Department HTKK user manual hosted on a provincial Tax Department website was inspected through indexed content:
- It identifies form 05/KK-TNCN under Circular 89 as effective from Q4/2026.
- It shows the associated appendix 05-1/PBT-KK-TNCN in the HTKK period-selection interface.
- The manual's table of contents identifies section 3.5.4 for 05/KK-TNCN, starting at page 73 of the manual; extracted content displays some return indicators, including [14]–[28], their units and summary relationships. This is partial UI/manual evidence, not a complete signed-form schema.
- The official Tax Service Portal procedure 2.002235 lists both 05/KK-TNCN and 05-1/PBT-KK-TNCN, and states that until the implementation timeline under Article 99(2) TT89, the TT80/2021 forms apply. This confirms the transition mechanism, not that the TT80 form is permanently applicable.
- The official Tax Service Portal procedure 1.008309 lists 05/QTT-TNCN and appendices 05-1/BK-QTT-TNCN, 05-2/BK-QTT-TNCN, 05-3/BK-QTT-TNCN; until the implementation timeline under Article 99(2) TT89, those forms use TT80/2021 templates. This confirms form identity and transitional rule only, not field-level schemas.

**No field-level schema has been promoted.** Types, lengths, required/conditional rules, precision, XML mapping and cross-form totals remain NOT_SPECIFIED_IN_SOURCE or NOT_VERIFIED for the requested annual forms.

Official sources:
- HTKK manual (Tax Department provincial site): https://hanoi.gdt.gov.vn/wps/wcm/connect/fc0c41b2-6f11-4314-9db3-41ae00621f14/TaiLieu_HDSD_HTKK_TT89.pdf
- Procedure 2.002235: https://dichvucong.gdt.gov.vn/tthc/homelogin/chi-tiet-tthc?maTTHC=2.002235
- Procedure 1.008309: https://dichvucong.gdt.gov.vn/tthc/homelogin/chi-tiet-tthc?maTTHC=1.008309
- Circular 89 record: https://vanban.chinhphu.vn/?classid=1&docid=218974&orggroupid=4&pageid=27160
- Decision 2551 record: https://congbao.chinhphu.vn/van-ban/quyet-dinh-so-2551-qd-btc-470485.htm

### 8.4 P1.1 gate status

- Decree 252: VERIFIED_PARTIAL (deadline rule and pages 21–23 inspected; full instrument not reviewed).
- Decree 253: VERIFIED_PARTIAL (Article 51(1)–(4) cross-checked; full instrument not reviewed).
- Circular 89: VERIFIED_PARTIAL (metadata and official explanatory/application evidence; signed full text/appendices not reviewed).
- Decision 2551: VERIFIED_PARTIAL (official Gazette metadata; no signed-text diff).
- Annual forms 05/QTT and 05-1/05-2/05-3: form identities and transition mechanism verified; field-level schemas NOT_VERIFIED.
- Quarterly form 05/KK and appendix 05-1/PBT-KK: Q4/2026 implementation evidence found; field schema partial only.
- Rounding, XML schema and eTax field validation: OPEN.
- Independent reviewer: INDEPENDENT_REVIEW_PENDING.

**Gate decision remains P1.1_INCOMPLETE.** Full-text and schema criteria are not met. No P2 or engine coding is authorized.


---

## 9. Incremental source inspection checkpoint — 14/12/2026

This checkpoint records direct inspection of the signed Government PDFs and Official Gazette signed correction text in this continuation. It is not a complete legal mapping and does not close P1.1.

### 9.1 Decree 252/2026/NĐ-CP — signed PDF inspection

The signed 133-page PDF was opened from the Government datafiles host. Directly inspected:
- Printed pages 1–10 (PDF pages 0–9): title/signature and opening provisions, scope and definitions; pages 7–10 include the electronic tax administration definitions, tax deadline computation rule, and beginning of taxpayer-publication rules.
- Printed pages 21–23 (PDF pages 20–22): Article 10 and Article 11.

| Provision | Directly observed rule | Project implication | Evidence status |
|---|---|---|---|
| Article 10(1) | For tax declared per occurrence, generally within 10 days from the following day after the tax obligation arises, subject to the stated e-invoice exception | Not a salary payroll periodicity rule; preserve as general filing rule only where relevant | VERIFIED_PARTIAL |
| Article 10(2) | Monthly declarations due by the 20th of the following month | Candidate monthly deadline rule; must be combined with TT89 transition/filing period rules before assigning 05/KK frequency | VERIFIED_PARTIAL |
| Article 10(3) | Quarterly declarations due by the last day of the first month of the following quarter | Quarterly filing deadline rule | VERIFIED_PARTIAL |
| Article 10(4) | Annual declarations due by the last day of the first month of the following calendar/fiscal year | General annual filing rule; distinguish from annual finalization return | VERIFIED_PARTIAL |
| Article 10(5)(a) | Annual tax-finalization return due by the last day of the third month after the end of the finalization period | Organization annual 2026 finalization: 31/03/2027 | VERIFIED_PARTIAL |
| Article 10(5)(b) | Specified cessation/restructuring cases: 45 days | Apply only to the events stated in the point | VERIFIED_PARTIAL |
| Article 10(5)(c) | Individual directly finalizing salary/wage PIT: last day of the fourth month after the calendar year end; special first-year 12-month presence rule follows | Separate from organization deadline; do not apply to income payer's 05/QTT deadline | VERIFIED_PARTIAL |
| Article 10(5)(d) | Foreign resident individual ending Vietnam employment contract before departure: 45 days | Separate case; verify conditions before use | VERIFIED_PARTIAL |
| Article 10(6)–(10) | Additional specific filing/deadline rules continue on page 22 | Not mapped in full here | OPEN |
| Article 11(1)–(8) | Cases not required to submit tax returns, including specified non-taxable/exempt situations, suspended business, no withholding in certain monthly/quarterly periods, and no salary/wage payment cases, with stated qualifications | No blanket exemption for every zero-payment period; test each statutory condition | VERIFIED_PARTIAL |

**Limit:** this is a page-sample/targeted inspection, not a full 133-page review. Articles outside the pages listed, remaining clauses of Article 10, and all other potentially relevant provisions remain open.

Official signed PDF: https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/252-ndcp.signed.pdf

### 9.2 Decree 253/2026/NĐ-CP — signed PDF inspection

The signed 61-page PDF was opened from the Government datafiles host. Directly inspected printed pages 1, 3–6, 9–10 (some intervening PDF page screenshots were unavailable in this pass). The visible provisions include:
- Article 1–2: scope and applicable subjects.
- Article 4–5: tax residence/non-residence provisions (only part of Article 4 was visible in this sample).
- Article 6: scope of taxable income for resident/non-resident individuals.
- Article 7: business income categories.
- Article 8: salary/wage income categories and some exclusions/benefits; visible text includes salary and wage, allowances/benefits, meal support over VND 1.2 million per person per month, employer-provided housing subject to a 15% cap as stated in the provision, and other benefits. The article is not yet fully transcribed because intervening pages were not successfully inspected.
- Article 9–11: beginning of investment income, transfer of capital and real-estate transfer categories.
- Article 51(1)–(4) remains cross-checked from the official Government publication recorded in SRC-016/SRC-023; the corresponding signed-PDF pages have not yet been directly inspected in this checkpoint.

| Provision | Directly observed rule | Project implication | Evidence status |
|---|---|---|---|
| Article 4 | Residence test includes presence and regular-place-of-residence conditions; only partial text visible | Do not encode the complete residence decision tree from this partial capture | VERIFIED_PARTIAL |
| Article 6(2) | Resident individual's taxable income includes income arising inside and outside Vietnam; non-resident scope is income arising in Vietnam | Scope control for residence classification | VERIFIED_PARTIAL |
| Article 7(1)–(6) | Business income categories include goods/services, licensed independent professions, agency, brokerage, business cooperation and e-commerce/digital-platform activity | Do not mix business income into payroll schema | VERIFIED_PARTIAL |
| Article 8(1)–(2) | Salary/wage includes salary, wages, remuneration and specified cash/non-cash benefits | Payroll classification starting point; exclusions/valuation require full article mapping | VERIFIED_PARTIAL |
| Article 8(2)(g) | Meal/shift meals paid above VND 1.2 million per person per month are included in taxable salary; stated direct meal provision is treated separately | Payroll benefit rule candidate; verify all clauses and effective transition before implementation | VERIFIED_PARTIAL |
| Article 8(2)(h) | Employer-provided housing, utilities and related services; where employer pays rent, taxable amount is determined by actual amount paid but capped at 15% of total taxable income at the unit, excluding housing/utilities | Candidate taxable-benefit computation; exact scope and exceptions need complete text | VERIFIED_PARTIAL |
| Article 51(1)–(4) | Annual finalization responsibilities, authorization conditions and cases of mandatory self-finalization | Keep as secondary official-publication cross-check until matching signed pages are read | VERIFIED_PARTIAL |

**Limit:** no claim that Decree 253 is fully reviewed. Articles 8, 47, 49, 50, 51, 69 and the relevant transition provisions require direct page-by-page confirmation from the signed copy. No payroll rule is promoted to production.

Official signed PDF: https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/253m-ndcp.signed.pdf

### 9.3 Decision 2551/QĐ-BTC — signed correction text extracted

The Official Gazette entry identifies Decision 2551/QĐ-BTC, issued and effective 15/09/2026. The signed PDF published in Official Gazette No. 524, pages 121–122, was text-extracted and inspected.

| Location | Original text corrected | Corrected text | Direct impact |
|---|---|---|---|
| Article 1 of Decision 2551, correcting Clause 5 Article 99 TT89 | The old replacement list includes 01/XSBHĐC, 01/BK-XSBHĐC | The corrected list uses 01/XSBHDCMG-CNKD, 01/BK-XSBHDCMG, alongside 01/TKN-CNKD, 02/CNKD-TNCN-QTT, 01/TCKT, 01/BK-KTHTKD | Correction is confined to the list of forms replaced under Clause 5 Article 99; it does not name the salary/wage annual forms 05/QTT or 05-1/05-2/05-3/BK-QTT |
| Article 2 | — | Correction forms an inseparable part of TT89 | Read TT89 Article 99(5) together with Decision 2551 |
| Article 3 | — | Decision effective from signing date | Effective 15/09/2026 |
| Article 4 | — | Responsibility for implementation | Administrative implementation clause |

**Impact boundary:** the signed correction itself does not amend the salary/wage form identifiers listed above. This finding is limited to the text of Decision 2551; it does not replace the still-pending full TT89 article/appendix review.

Official Gazette entry and signed files: https://congbao.chinhphu.vn/van-ban/quyet-dinh-so-2551-qd-btc-470485.htm

### 9.4 Stage status after this checkpoint

- Step 1 (full signed NĐ252/NĐ253 article-by-article map): IN PROGRESS — targeted pages inspected; not complete.
- Step 2 (signed TT89 + QĐ2551 direct comparison): QĐ2551 correction text inspected; TT89 signed text and annexes not yet fully read; comparison INCOMPLETE.
- Steps 3–5: NOT STARTED / BLOCKED by missing signed-form extraction and schemas.
- Legal and business independent reviewer: not yet assigned; no approval recorded.
- P1.1 remains INCOMPLETE. No engine implementation, XML generation, eTax submission or production use is approved.


---

## 10. Rà soát tiếp NĐ252/NĐ253 — bản ký, tranche 2 — 14/12/2026

Đã xem trực tiếp thêm các trang bản ký để lập bảng điều khoản cho nhóm quy tắc liên quan đến tiền lương, tiền công, khấu trừ và quyết toán. Bảng làm việc lưu tại `audit/DECREE_252_253_ARTICLE_MAP_2026-12-14.md`.

### NĐ252
- Trang in 12–13: Điều 6 về đăng ký thuế; có đăng ký điện tử/liên thông, đăng ký trực tiếp và thời hạn đăng ký thay cho cá nhân/người phụ thuộc.
- Trang in 21–23: Điều 10 về thời hạn nộp hồ sơ khai thuế; Điều 11 về trường hợp không phải nộp hồ sơ.
- Trang in 24–27: Điều 12 về khai bổ sung; có nhánh theo trạng thái thanh tra/kiểm tra/điều tra, sai sót và xử lý nghĩa vụ thuế.
- Chưa rà soát đủ 133 trang; các điều về nộp thuế, hoàn thuế, tiền chậm nộp, xử lý hồ sơ và giao dịch điện tử còn phải rà soát.

### NĐ253
- Trang in 4–9: Điều 8 về thu nhập tiền lương, tiền công; đã thấy nhóm lợi ích, khoán chi, tiền ăn giữa ca, nhà ở, phụ cấp và khoản không tính vào thu nhập chịu thuế. Chưa coi là trích xuất đủ Điều 8.
- Trang in 13: Điều 17 về quy đổi thu nhập chịu thuế bằng ngoại tệ/hiện vật.
- Trang in 18: Điều 26–27 về tiền lương làm đêm/làm thêm/không nghỉ phép và tiền lương hưu.
- Trang in 31–35: Điều 47–50 về giảm trừ gia cảnh, người phụ thuộc, giảm trừ khác và khấu trừ thuế; Điều 50 mới xem một phần.
- Trang in 38–39: Điều 51 về trách nhiệm quyết toán và trường hợp ủy quyền.
- Trang in 52: Điều 64 về thu nhập tiền lương, tiền công của cá nhân không cư trú.
- Trang in 54–56: Điều 66–68 về kỳ tính thuế, khấu trừ/khai/nộp thay, quyết toán và hoàn thuế.
- Trang in 57: Điều 69–70 về hiệu lực và chuyển tiếp; ghi nhận quy định chuyển tiếp cho tiền lương, tiền công năm 2026.
- Một số trang không đọc được trong phiên; nhiều khoản/điểm cần đối chiếu thêm.

### Các điểm kiểm soát
1. Không đồng nhất “không phát sinh trả thu nhập” với “có trả nhưng không phát sinh khấu trừ”.
2. Không đồng nhất hạn quyết toán tổ chức theo Điều 10(5)(a) NĐ252 với hạn cá nhân tự quyết toán tại Điều 10(5)(c).
3. Điều 12 NĐ252 có nhánh khai bổ sung theo trạng thái thanh tra/kiểm tra/điều tra và tính chất sai sót.
4. Điều 50 và 67 NĐ253 có nhiều loại thu nhập/chủ thể chi trả và ngoại lệ; chưa thể rút thành một quy tắc khấu trừ duy nhất.
5. Điều 70 NĐ253 cần ánh xạ vào kỳ khai 2026; không yêu cầu nộp lại hồ sơ tháng/quý đã khai trước ngày Nghị định hiệu lực trong phạm vi khoản 2, mà điều chỉnh ở quyết toán năm 2026.

**Gate:** vẫn P1.1_INCOMPLETE. Bảng điều khoản có trạng thái VERIFIED_PARTIAL; chưa phải thẩm định pháp lý, chưa đóng BLK-004.


---

## 11. Rà soát ngoại lệ bổ sung NĐ252/NĐ253 và đối chiếu Công báo — 14/12/2026

Bản ghi chi tiết: [DECREE_252_253_SUPPLEMENT_2026-12-14.md](DECREE_252_253_SUPPLEMENT_2026-12-14.md).

### 11.1. NĐ252
- Đã xem trực tiếp trang in 21–27 của PDF ký: Điều 10 khoản 1–10; Điều 11 khoản 1–13; Điều 12 khoản 1–10.
- Điều 10 đã phân nhánh thời hạn khai từng lần, tháng, quý, năm, quyết toán tổ chức, quyết toán cá nhân, chấm dứt/tái cơ cấu, người nước ngoài xuất cảnh, dầu khí, bất động sản và hải quan. Không gom các hạn 10 ngày/45 ngày/35 ngày thành hạn chung.
- Điều 11 đã đọc các nhóm trường hợp không phải nộp hồ sơ. Đặc biệt: khoản 6 có ngoại lệ ở kỳ cuối năm và khi có sự kiện tổ chức; khoản 7 là trường hợp không phát sinh trả thu nhập tiền lương/tiền công. Hai trạng thái này không đồng nhất.
- Điều 12 đã đọc các nhánh khai bổ sung liên quan điều tra, thanh tra/kiểm tra, kết luận/quyết định, sai sót tăng/giảm nghĩa vụ, thuế GTGT chuyển kỳ và giới hạn 05 năm trong trường hợp được nêu. Không xây dựng một luồng khai bổ sung chung.

### 11.2. NĐ253
- Đã xem trực tiếp thêm các trang in 31–39, 55–57 và 58 (trang ký cuối); nội dung bao gồm Điều 47–51, Điều 66–70. Các trang in 35–37 cho thấy Điều 50 có ngoại lệ theo ngưỡng 05 triệu đồng/lần, yêu cầu khấu trừ theo yêu cầu đối với khoản dưới ngưỡng, cam kết không khấu trừ theo điều kiện và quy tắc riêng với hợp đồng từ 03 tháng; có các nhánh ESOP/bảo hiểm riêng.
- Điều 47–49 được bổ sung các điều kiện về nhóm người phụ thuộc, đăng ký, không trùng người phụ thuộc, hồ sơ và điều kiện giảm trừ y tế/giáo dục/từ thiện.
- Điều 51 có ngoại lệ quyết toán và điều kiện ủy quyền; trường hợp yêu cầu giảm thuế theo Điều 40 hoặc giảm trừ theo Điều 49 thuộc nhánh tự quyết toán theo khoản 3.
- Điều 67(4) có danh mục ngoại lệ không khấu trừ/khai thay/nộp thay, nhưng ảnh trang in 55–56 chưa thu được đầy đủ để bóc từng điểm. Chưa thể xác nhận toàn bộ ngoại lệ Điều 67.
- Điều 68 về hoàn thuế; Điều 69 về hiệu lực; Điều 70(1)–(2) về người phụ thuộc các kỳ trước và chuyển tiếp tiền lương/tiền công năm 2026 đã được xem trực tiếp.

### 11.3. Đối chiếu bản ký Công báo
- Công báo số 401 liệt kê NĐ252; Công báo số 402 liệt kê NĐ253. Metadata khớp số hiệu, trích yếu, ngày ban hành 30/06/2026 và hiệu lực 01/07/2026 với hồ sơ trên Cổng TTĐT Chính phủ.
- Đã mở PDF ký trên máy chủ Chính phủ và xem trực tiếp các trang nêu trên. Chưa đọc/so sánh được nội dung tệp PDF/DOCX tải từ Công báo; vì vậy không kết luận hai bản đồng nhất về nội dung, dấu/ký, số trang hoặc phụ lục.
- BLK-015 được mở riêng để chặn việc nâng trạng thái pháp lý khi chưa có đối chiếu văn bản theo từng trang.

### 11.4. Gate
- Step 1: IN PROGRESS — không hoàn tất. Điều 67(4), toàn văn các điều còn lại và đối chiếu nội dung bản Công báo vẫn mở.
- Step 2 TT89/QĐ2551: NOT STARTED trong đợt này; không chuyển bước.
- P2, Tax Engine, XML, eTax: NOT AUTHORIZED.
- P1.1: INCOMPLETE; không đóng gate; independent legal/operational review vẫn pending.
