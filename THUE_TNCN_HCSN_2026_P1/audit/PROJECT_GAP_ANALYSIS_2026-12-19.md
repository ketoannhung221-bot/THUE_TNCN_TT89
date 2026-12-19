# BÁO CÁO KIỂM TOÁN TÌNH TRẠNG VÀ KHOẢNG TRỐNG DỰ ÁN
## THUE_TNCN_HCSN — chốt rà soát ngày 19/12/2026

**Repository:** https://github.com/ketoannhung221-bot/THUE_TNCN_TT89  
**Nhánh báo cáo:** `work/recovery-hardening-2026-12-19`  
**Nhánh nền kế thừa:** `work/p2-platform-foundation-2026-12-14`  
**HEAD tại thời điểm lập báo cáo:** `f377c6d6f64e2191ee4988e101c8cd15fb9cfe57`  
**Phân loại:** Báo cáo kiểm toán hồ sơ và kỹ thuật. Không phải phê duyệt pháp lý, nghiệm thu độc lập hay chấp thuận phát hành.

---

## 1. Kết luận điều hành

**Trạng thái dự án: INCOMPLETE — NOT ACCEPTED — NOT RELEASED.**

Dự án đã có ba lớp công việc: hồ sơ pháp lý P1, giao diện MVP 0.1.0 và nền tảng backend P2. Những thành phần này tồn tại trên các nhánh Git riêng, nhưng chưa kết hợp thành một sản phẩm thuế hoàn chỉnh, chưa có Tax Engine được phê duyệt và chưa có xác nhận biểu mẫu hoặc vận hành thực tế.

Kết quả kiểm tra hồ sơ hiện tại:

| Chỉ tiêu | Kết quả |
|---|---:|
| Blocker đang đăng ký | 25 |
| CRITICAL | 10 |
| HIGH | 12 |
| MEDIUM | 3 |
| OPEN | 19 |
| PARTIAL_VERIFIED | 3 |
| VERIFIED_PARTIAL | 3 |
| Nguồn trong Source Manifest | 58 |
| Ma trận điều NĐ252/NĐ253 | 146 |
| Điều VERIFIED_PARTIAL | 35 |
| Điều OPEN | 111 |
| Điều VERIFIED toàn phần | 0 |
| Reviewer độc lập | NOT PERFORMED |
| Tax Engine production | Chưa có |
| Commercial release | NOT APPROVED |

Không được dùng các con số trong legal-rule registry hoặc 8 ví dụ tính lũy tiến làm tham số production. Tệp `tests/test-results.md` ghi rõ các vector chưa chạy trên engine và chưa được phê duyệt pháp lý.

**Mốc 20:00 ngày 19/12/2026 không phải căn cứ để rút ngắn cổng pháp lý, bảo mật hoặc reviewer.** Trong phiên này có thể sửa hồ sơ, khắc phục công cụ, chạy CI và xuất snapshot; không có căn cứ để xác nhận một sản phẩm thuế thương mại đã sẵn sàng.

---

## 2. Baseline Git và lịch sử dự án

### 2.1. Các nhánh gốc

| Nhánh | HEAD nền đã kiểm tra | Quan hệ với main | Nội dung chính |
|---|---|---:|---|
| `main` | `29cd7b0e0ce300fa2219e2cde37b347e23e0c409` | Gốc | README rất ngắn, Agent Skill/tài liệu tham khảo |
| `work/p1-legal-gate-2026-12-14` | `3251a4ec4bc72f8e54a12cdabb7e01817e024818` | ahead 94 commit | Legal registry, article map, source manifest, blocker register, form registry, đặc tả sơ bộ |
| `work/commercial-mvp-2026-12-14` | `67bd1907824616b177f04bf765381573142459f1` | ahead 105 commit | Giao diện demo, Google Apps Script UI, hướng dẫn triển khai preview |
| `work/p2-platform-foundation-2026-12-14` | `0e1ac51a0aafc361487b0d7d7d57a66e69e4ca1b` | ahead 166 commit | Kế thừa MVP, bổ sung FastAPI/PostgreSQL, RBAC cơ bản, RLS, import, maker-checker, audit |
| `work/recovery-hardening-2026-12-19` | `f377c6d6f64e2191ee4988e101c8cd15fb9cfe57` | Nhánh recovery cô lập từ P2 | Sửa lỗi OCR, mở rộng bằng chứng pháp lý, bổ sung blocker privacy/security và báo cáo cập nhật |

`main`, P1, MVP và P2 không bị sửa trong đợt recovery. Không thực hiện merge, release hoặc thay đổi lịch sử.

### 2.2. PR và kiểm soát repository

- PR #1 là draft, head `work/p2-platform-foundation-2026-12-14`, base `work/commercial-mvp-2026-12-14`; chưa merge, chưa có review hoặc comment độc lập.
- Repository hiện ở chế độ PUBLIC.
- Metadata nhánh cho thấy `main` và các nhánh công việc đều `protected=false`.
- Không có xác nhận về required status checks, CODEOWNERS, bắt buộc reviewer hoặc branch ruleset.

Đây là rủi ro quản trị mã nguồn. Không tự chuyển repository sang private, thay ruleset hoặc thay trạng thái PR khi chưa có quyết định của chủ dự án.

---

## 3. Phần đã làm được — đúng mức bằng chứng

### 3.1. P1 — kiểm toán pháp lý và biểu mẫu

Đã tạo được bộ hồ sơ có cấu trúc:
- `SOURCE_MANIFEST.csv`
- `BLOCKER_REGISTER.csv`
- `ARTICLE_COVERAGE_STATUS_2026-12-14.csv`
- Article Map NĐ252/NĐ253
- Legal/Form Review, Audit Report, Decision Log
- Legal Rule Registry, Form Registry, Data Dictionary và Tax Engine Specification
- Test Vectors và báo cáo kết quả test
- Prompt tiếp tục P1 và gói bàn giao reviewer độc lập.

Tuy nhiên, 146 dòng ma trận điều khoản của NĐ252/NĐ253 hiện chỉ có 35 VERIFIED_PARTIAL và 111 OPEN. Không có điều nào VERIFIED toàn phần. Việc lập bảng điều khoản không thay thế đọc và đối chiếu toàn văn.

### 3.2. MVP giao diện 0.1.0

Có giao diện bảy phân hệ:
1. Tổng quan.
2. Hồ sơ cá nhân.
3. Khoản thực chi.
4. Kiểm soát khấu trừ.
5. Kê khai quý.
6. Quyết toán năm.
7. Hồ sơ và xuất dữ liệu.

Giao diện cho phép thao tác dữ liệu giả lập và xuất CSV. Đây là prototype, dữ liệu lưu trong `localStorage`. Không có tích hợp backend, đăng nhập, phân quyền đơn vị, mã hóa, sao lưu, nhật ký audit hoặc phê duyệt trên server. Không nhập dữ liệu người nộp thuế thật.

GitHub Actions của MVP có lần chạy static checks thành công trên commit `67bd190...`; đây là kiểm tra cấu trúc và cú pháp JavaScript, không phải nghiệm thu chức năng trình duyệt hoặc Apps Script runtime.

### 3.3. P2 — nền tảng backend

Đã có:
- FastAPI.
- PostgreSQL schema và RLS.
- Google OIDC ID-token validation.
- Membership và role theo đơn vị.
- Import Excel theo mẫu kỹ thuật, kiểm tra header, formula, giới hạn kích thước/dòng và Decimal.
- Staging batch, maker-checker, audit event hash-chain.
- Đối chiếu dữ liệu nguồn với ledger.
- CSV export có trung hòa công thức.
- Docker Compose môi trường phát triển.
- Test import, reconciliation, CSV safety và RLS smoke.

GitHub Actions P2 chạy thành công tại run `50463195826`, commit `490db960af792348045d402de20abe011c7885df`. Các bước đã chạy gồm migration PostgreSQL, cấu hình Docker Compose, RLS smoke test, Ruff và pytest.

**Giới hạn:** CI xanh chứng minh bộ kiểm thử tự động đã định nghĩa chạy được trên môi trường CI. Nó không chứng minh triển khai production, kết nối Google Workspace thật, an toàn đa đơn vị đầy đủ hoặc nghiệp vụ thuế chính xác.

### 3.4. Đợt recovery 19/12/2026

Trên nhánh cô lập đã:
- Sửa lỗi TSV delimiter hai ký tự thành ký tự tab đơn `chr(9)`.
- Bổ sung nhánh recovery vào trigger của workflow trích xuất.
- Bổ sung nguồn HTKK 5.8.7, TTHC 1.6.0, QĐ2551, TT89, TT90, TTHC 1.008309/2.002235 và luật bảo vệ dữ liệu/an ninh mạng vào manifest.
- Thêm blocker BLK-016 đến BLK-022.
- Bổ sung DEC-018 đến DEC-021.
- Tạo báo cáo cập nhật ngày 19/12.
- Bổ sung probe `pdfsig` và so sánh tương đồng text theo từng trang trong script P0.

Workflow trích xuất mới nhất tại thời điểm cập nhật: run `50464770786`, trạng thái QUEUED (run `50464591680` trước đó đang IN_PROGRESS). Chưa có kết quả cuối và chưa có artifact. Không ghi nhận PASS cho việc trích xuất, đối chiếu hoặc kiểm tra chữ ký.

---

## 4. Khoảng trống pháp lý và biểu mẫu

### 4.1. NĐ252 và NĐ253

**BLOCKER CRITICAL:** Chưa hoàn thành đối chiếu toàn văn bản ký và bản Công báo theo từng trang/điều/khoản/điểm. Các lần chạy trước cho thấy công cụ trích xuất PDF lỗi. Công cụ mới đã sửa lỗi delimiter và thêm báo cáo so sánh, nhưng run mới chưa hoàn tất.

Các nội dung phải rà soát:
- Tất cả điều khoản, phụ lục và điều khoản chuyển tiếp.
- Nghĩa vụ tổ chức trả thu nhập.
- Chủ thể khấu trừ, khai thay/nộp thay, cá nhân tự khai.
- Cư trú, loại thu nhập, trường hợp miễn/không chịu thuế.
- Thời hạn, khai bổ sung, nộp thuế, hoàn thuế, tiền chậm nộp.
- Giao dịch điện tử, tiếp nhận và kết quả xử lý hồ sơ.
- Toàn bộ ngoại lệ và viện dẫn chéo, nhất là các khoản có nhiều điều kiện.

### 4.2. TT89 và QĐ2551

Metadata Chính phủ xác nhận TT89/2026/TT-BTC ban hành 30/06/2026, hiệu lực 01/07/2026, người ký Cao Anh Tuấn; trang metadata liệt kê riêng PDF ký chính và PDF đính chính.

QĐ2551/QĐ-BTC đã được xem trên bản Công báo số 524. Văn bản đính chính khoản 5 Điều 99 TT89, gồm danh mục mẫu hộ/cá nhân kinh doanh và xổ số. Bản nội dung đã kiểm tra không nêu 05/QTT hoặc ba phụ lục quyết toán tiền lương.

**Chưa hoàn tất:** đọc toàn văn TT89 bản ký, toàn bộ phụ lục và điều khoản chuyển tiếp; kiểm tra PDF đính chính trực tiếp; so sánh tệp đính chính với QĐ2551 Công báo; tính toàn vẹn và chữ ký số.

### 4.3. Bộ mẫu payroll

Các mẫu phải có hồ sơ độc lập:
- 05/KK-TNCN.
- 05-1/PBT-KK-TNCN.
- 05/QTT-TNCN.
- 05-1/BK-QTT-TNCN.
- 05-2/BK-QTT-TNCN.
- 05-3/BK-QTT-TNCN.

Cần khóa field-level schema theo bản phụ lục chính thức và phiên bản kênh thực tế: mã chỉ tiêu, kiểu dữ liệu, độ dài, required/conditional, bảng lặp, công thức, cross-field validation, tổng hợp và XML mapping. Tên mẫu trên catalog không chứng minh đã triển khai ở tất cả các kênh.

### 4.4. Catalog Dịch vụ công Thuế

Hai trang chính thức có nội dung chưa nhất quán:
- 1.008309 liệt kê mẫu 05/QTT và ba phụ lục theo TT89, nhưng đồng thời ghi tiếp tục dùng TT80 cho đến lộ trình khoản 2 Điều 99.
- 2.002235 liệt kê 05/KK và 05-1/PBT theo TT89, nhưng giữ nội dung chuyển tiếp TT80 tương tự.
- Trang 1.008309 ghi ngày Luật 109/2025/QH15 là 10/12/2026; metadata Chính phủ ghi 10/12/2025.

Trạng thái phải giữ `CONFLICT — CATALOG PAGE`. Chưa gửi yêu cầu chính thức đến đơn vị quản trị catalog trong checkpoint này. Không được ghi là đã gửi hoặc tự suy diễn thời điểm rollout.

### 4.5. HTKK và kênh TTHC hiện hành

- Cục Thuế thông báo HTKK 5.8.6 hỗ trợ 05/QTT-TNCN từ 28/11/2026.
- Cục Thuế thông báo HTKK 5.8.7 ngày 15/12/2026, sử dụng từ 16/12/2026. Nội dung liên quan 05/KK-TNCN là thay đổi cảnh báo kiểm tra [13] với [18] (mẫu TT80) và [17] (mẫu TT89), cùng cập nhật XML cho bảng kê chi tiết số thuế đã nộp thay.
- Thông báo 5.8.7 không nêu 05/QTT; không suy ra schema 05/QTT đã đổi.
- TTHC 1.6.0/eTax Mobile 3.5.2/iTaxViewer 2.9.3 được thông báo ngày 17/12/2026 để đáp ứng TT90 về đăng ký thuế; không xem đó là bằng chứng thay schema 05/QTT.
- Chưa tải/cài HTKK 5.8.7 trên Windows, chưa xác minh chữ ký/hash/version/build, chưa test XML và chưa lưu log/screenshot runtime.
- Đường tải trên trang hỗ trợ kê khai đã được ghi nhận chuyển hướng sang dịch vụ bên thứ ba; chưa coi đây là bộ cài chính chủ đã xác minh.

### 4.6. TT90 — đăng ký thuế và người phụ thuộc

TT90/2026/TT-BTC là văn bản có ảnh hưởng đến thiết kế hồ sơ cá nhân. Các luồng đăng ký thuế, thay đổi thông tin, ủy quyền cơ quan chi trả, hồ sơ người phụ thuộc và thông báo mã số thuế phải tách khỏi Tax Engine.

Prototype hiện không có module này. Cần quyết định ở cấp sản phẩm:
- Đưa Taxpayer Registration/Dependent Registry vào phạm vi MVP; hoặc
- Ghi rõ ngoài phạm vi, nhưng không được giả vờ hệ thống đã quản lý đủ hồ sơ cá nhân/người phụ thuộc.

Nếu triển khai, phải xử lý dữ liệu định danh, giấy tờ và thông tin người phụ thuộc theo phân quyền, mã hóa, masking, retention và audit riêng.

---

## 5. Khoảng trống kiến trúc và sản phẩm

### 5.1. Hai phần mềm chưa thành một hệ thống

Giao diện Apps Script hiện gọi `localStorage`; backend FastAPI có API riêng. Chưa có:
- API client hoặc service layer trong giao diện.
- Login flow/OIDC frontend.
- Chọn đơn vị và kiểm tra quyền trước khi hiển thị.
- CRUD hồ sơ người nhận thu nhập.
- CRUD người phụ thuộc.
- Quy trình đăng ký thuế theo TT90.
- Luồng nhập dữ liệu lương có mapping theo từng nguồn.
- Luồng chứng từ nguồn và quản lý tệp an toàn.
- Workflow phê duyệt/điều chỉnh dữ liệu đầu cuối.
- Tích hợp kết quả đối chiếu trở lại giao diện.

### 5.2. Dữ liệu và domain model còn thiếu

Cơ sở dữ liệu P2 mới bao phủ units/users/memberships/import batches/import rows/payments/approvals/audit events. Thiếu hoặc chưa đặc tả đầy đủ:
- Employee/person profile và phiên bản thông tin theo thời gian.
- Taxpayer registration và ủy quyền.
- Dependent registry và lịch sử giảm trừ.
- Income components, loại thu nhập và căn cứ miễn/không chịu thuế.
- Source documents/evidence files.
- Contract/employment events và trạng thái cư trú.
- Insurance/deduction records và kỳ áp dụng.
- Tax rule set, legal source/effective date và supersession.
- Calculation run, immutable input snapshot, trace và exception.
- Form version/field schema và mapping.
- Return preparation, amendment, export, receipt/status.
- Retention/deletion policy và record of processing.

### 5.3. Tax Engine

Hiện không có engine production. Đặc tả hiện tại chỉ là draft. Những việc bắt buộc:
- Ruleset tách 2026/2027.
- Rule selection theo tax year, ngày phát sinh, effective from/to, residency, subject, income type và legal priority.
- Decimal/fixed-point; policy precision, rounding point/mode phải dựa trên nguồn chính thức.
- Immutable input snapshots và trace có thể truy vết.
- Fail closed khi rule không tồn tại/mâu thuẫn/không duy nhất.
- Phân loại thành phần thu nhập có chứng cứ; không tự mặc định phụ cấp được miễn.
- Tách khấu trừ định kỳ khỏi quyết toán năm.
- Đối chiếu cá nhân ↔ đơn vị ↔ sổ khấu trừ ↔ chứng từ nộp NSNN.
- Không áp NĐ398/NQ43 vào tiền lương khi chưa có căn cứ; không đưa NĐ399 thành thuế suất PIT.

### 5.4. Biểu mẫu/XML và khai bổ sung

Không được tạo XML bằng cách đoán schema. Cần:
- Schema chính thức và version.
- Mapping 1:1 form field ↔ data element ↔ calculation trace.
- Required/conditional, repeatable groups, field lengths, date/number formats.
- Control tổng và cross-form reconciliation.
- Import/export XML do HTKK hoặc hệ thống chính thức tạo.
- Golden files đã ẩn danh/được phép sử dụng.
- Kiểm tra round-trip và diff với XML mẫu của HTKK.
- Quy trình khai bổ sung, lần bổ sung, tham chiếu kỳ gốc, lý do, chênh lệch và phê duyệt.

---

## 6. Bảo mật, dữ liệu cá nhân và vận hành

Các luật/văn bản phải đưa vào legal perimeter: Luật 91/2025/QH15, NĐ356/2025/NĐ-CP, NĐ330/2026/NĐ-CP, Luật 116/2025/QH15 và văn bản hợp nhất Luật Giao dịch điện tử 154/2026/VBHN-LQ-VPQH. Trong checkpoint này mới xác minh metadata; chưa rà soát toàn văn và chưa kết luận nghĩa vụ chi tiết của từng vai trò xử lý dữ liệu.

Các hạng mục bắt buộc trước production:
1. Phân định bên kiểm soát/bên xử lý và trách nhiệm từng đơn vị.
2. Data inventory, data classification, processing purpose/legal basis.
3. DPIA/transfer impact assessment nếu luật yêu cầu.
4. DPA với nhà cung cấp cloud/AI/hosting.
5. Mã hóa at rest/in transit, quản lý khóa và vòng đời secret.
6. MFA/least privilege, session management, tenant isolation adversarial tests.
7. Audit tamper-evidence kết hợp backup bất biến tách biệt.
8. Rate limit, WAF, security headers, CORS/CSRF review.
9. Malware scan và quarantine với file upload.
10. Retention/deletion, subject requests, breach notification và incident response.
11. Backup/restore test, RTO/RPO, DR, monitoring, alert, log masking.
12. SAST/DAST/SCA/SBOM/pentest và reviewer bảo mật độc lập.

Không dùng localStorage cho dữ liệu định danh hoặc dữ liệu thuế thật. Không dùng password phát triển trong Docker Compose cho production. Không để production database role là table owner hoặc BYPASSRLS.

---

## 7. Lỗ hổng kiểm thử và chất lượng

Bộ test hiện tại rất nhỏ so với mục tiêu:
- Không có test Tax Engine.
- Không có approved golden tax outputs.
- Không có legal-rule regression.
- Không có full API integration test với Google OIDC.
- Không có role matrix đầy đủ.
- RLS smoke mới chứng minh một kịch bản đọc giới hạn, chưa chứng minh mọi thao tác đọc/ghi chéo tenant đều bị chặn.
- Không có concurrency test cho audit hash chain/import.
- Không có import idempotency/rollback/partial-write matrix.
- Không có tests về ambiguous reconciliation, duplicate source keys và unmatched duplicates.
- Không có browser e2e cho Apps Script UI.
- Không có front-end ↔ backend integration test.
- Không có HTKK runtime, XML round-trip hoặc live eForm test.
- Không có backup/restore, disaster recovery, performance/load hoặc accessibility review.
- Không có independent security/legal/accounting QA.

**Điểm cần sửa trong logic đối chiếu:** hàm reconciliation hiện xử lý candidates theo key; khi không tìm thấy exact amount, có thể lấy candidate đầu tiên để báo mismatch. Trường hợp có nhiều giao dịch trùng key cần quy tắc matching xác định và không được ghép ngẫu nhiên. Phải tạo test cho duplicate ambiguity trước khi tin kết quả đối chiếu.

---

## 8. Lộ trình tối ưu có điều kiện

| Cổng | Việc phải hoàn tất | Điều kiện qua cổng |
|---|---|---|
| G0 — Baseline & governance | Branch protection, visibility decision, commit/manifest, PR review rules | Không sửa main; baseline và quyền được kiểm soát |
| G1 — Legal evidence | Đọc PDF gốc, đối chiếu Công báo, TT89/QĐ2551/TT90, luật dữ liệu và an ninh mạng | Không còn blocker pháp lý CRITICAL; reviewer độc lập xác nhận |
| G2 — Form schema | 05/KK, PL 05-1/PBT, 05/QTT và 3 phụ lục; xác nhận rollout từng kênh | Schema versioned, field mapping, cross-field validation được chứng minh |
| G3 — Domain/data | Data Dictionary, identity, dependents, payments, evidence, tax rules, calculation trace | Migration/versioned schema, tenant isolation test và data owner sign-off |
| G4 — Tax Engine | Implement deterministic Decimal engine theo ruleset đã duyệt | Golden tests 100% pass; regression; independent tax/legal validation |
| G5 — Platform integration | Frontend auth, backend API, unit selection, workflow, import/export | E2E test từ nhập dữ liệu đến báo cáo và phê duyệt |
| G6 — Compliance/security | Privacy assessment, DPA, encryption, logs, backup/restore, pentest | No critical/high security finding mở; privacy/security sign-off |
| G7 — Tax channel testing | HTKK 5.8.7, XML, eForm, khai bổ sung, VNeID/eTax theo quyền được cấp | Runtime evidence, expected/actual, screenshot/log và safe test |
| G8 — UAT & release | Maker-checker UAT, reviewer độc lập, hướng dẫn, support, rollback | Owner approval + independent sign-off + toàn bộ gate PASS |

Không được gộp G1/G2 vào G4 chỉ để bắt đầu viết engine sớm. Có thể phát triển hạ tầng không phụ thuộc luật, nhưng mọi tính năng làm ra phải được gắn nhãn DRAFT/NOT APPROVED cho đến khi cổng tương ứng đóng.

---

## 9. Quyết định nghiệm thu tại 19/12/2026

| Hạng mục | Trạng thái |
|---|---|
| P1 Legal Gate | BLOCKED / INCOMPLETE |
| UI MVP 0.1.0 | PREVIEW ONLY |
| P2 Platform Foundation | CI PASS ở commit được nêu; runtime/deployment/independent review chưa PASS |
| Tax Engine | NOT IMPLEMENTED |
| Official form schema | BLOCKED |
| HTKK 5.8.7 Windows test | NOT TESTED |
| XML/eForm/VNeID live flow | NOT TESTED |
| Privacy/security assessment | NOT PERFORMED |
| Independent legal/tax/security QA | NOT PERFORMED |
| Commercial release | NOT APPROVED |

**Kết luận:** Chỉ có thể phát hành snapshot nghiên cứu/kỹ thuật chưa hoàn tất (RESEARCH SNAPSHOT / INCOMPLETE). Không được đặt tên FINAL, APPROVED, READY FOR TAX FILING hoặc COMMERCIAL READY.

## 10. Link bằng chứng chính

- Recovery branch: https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/tree/work/recovery-hardening-2026-12-19
- P2 CI pass: https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50463195826
- P0 extraction run đang xử lý: https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/actions/runs/50463986589
- Draft PR #1: https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/pull/1
- Official HTKK 5.8.7: https://www.gdt.gov.vn/wps/wcm/connect/gdt%2Bcontent/sa_gdt/htkk/info_sup_declare/c66de336-e2de-4e03-9642-93744199722a
- TTHC 1.008309: https://dichvucong.gdt.gov.vn/tthc/homelogin/chi-tiet-tthc?maTTHC=1.008309
- TTHC 2.002235: https://dichvucong.gdt.gov.vn/tthc/homelogin/chi-tiet-tthc?maTTHC=2.002235
- TT90 metadata: https://vanban.chinhphu.vn/?classid=1&docid=218839&pageid=27160
- TT89 metadata: https://vanban.chinhphu.vn/?docid=218974&pageid=27160

**Disclaimer:** Đây là kết quả rà soát kỹ thuật và hồ sơ bằng nguồn công khai. Không thay thế thẩm định của chuyên gia pháp lý/thuế/bảo mật độc lập, không phải xác nhận của cơ quan thuế và không tạo quyền sử dụng dữ liệu thật hoặc nộp hồ sơ thuế.

---

## 11. Kiến trúc mục tiêu khuyến nghị

Với mục tiêu bán cho nhiều đơn vị HCSN, kiến trúc nên được chia thành các lớp:

| Lớp | Định hướng | Vai trò |
|---|---|---|
| Frontend | Web client responsive, OIDC/Google Workspace identity | Giao diện nghiệp vụ, hiển thị theo tenant/unit |
| API | FastAPI hiện có, versioned REST | AuthN/AuthZ, workflow, validation, audit, business services |
| Database | PostgreSQL hiện có, tenant/unit RLS | System of record, versioned snapshots, immutable records |
| Rules | Tax Rule Service độc lập, Decimal | Chỉ chạy khi Legal Gate và form schema đã khóa |
| Forms | Form Registry + Mapping Engine | Quản lý schema/versions; không hardcode vào UI |
| Files | Object storage được mã hóa, malware scanning | Chứng từ, hồ sơ, export, retention |
| Workflow | Background jobs / queue có retry và idempotency | Import, reconcile, notify, controlled export |
| Monitoring | Centralized logs/metrics/traces, alert | Giám sát, audit, incident response |
| Workspace | Apps Script/Sheets/Drive connectors có quyền tối thiểu | Nhập/xuất nội bộ và automation có kiểm soát |
| Portal | Google Sites hoặc public site | Tài liệu, hướng dẫn, thông tin sản phẩm; không lưu dữ liệu thuế |

**Phương án đề xuất:** giữ FastAPI/PostgreSQL P2 làm nền; không thay framework backend. Giữ giao diện MVP làm tài liệu UX/baseline; xây lớp frontend web gọi API có OIDC/tenant authorization. Apps Script tiếp tục là adapter/connector cho Google Workspace hoặc tiện ích triển khai nội bộ, không được giữ dữ liệu chính trong localStorage. Google Sites là cổng nội dung, không phải nơi thực thi nghiệp vụ.

**Lý do:** mục tiêu multi-tenant, role-based authorization, RLS, kiểm toán, lưu trữ chứng từ, backup/restore và quản lý secrets cần một system of record và API security boundary nhất quán. LocalStorage và Apps Script HTML Service hiện tại chỉ đáp ứng demo/preview.

**Phương án không khuyến nghị:** triển khai sản phẩm thương mại bằng cách chỉ deploy giao diện hiện tại trên Apps Script, lưu state trong localStorage hoặc dùng Google Sheets như database cho mọi giao dịch thuế. Chỉ cân nhắc phương án Workspace-first nếu sản phẩm được thu hẹp thành công cụ nội bộ một đơn vị, có tenant/scope/role rõ và được privacy/security reviewer chấp thuận.


## 12. Ma trận truy vết yêu cầu
Ma trận `REQUIREMENT_TRACEABILITY_2026-12-19.md` được lập để đối chiếu từng yêu cầu với bằng chứng UI/backend/test và trạng thái. Ma trận phân biệt rõ IMPLEMENTED, PREVIEW ONLY, CI PASS, PARTIAL, BLOCKED và NOT TESTED; không suy từ một bằng chứng sang nghiệm thu toàn hệ thống.
