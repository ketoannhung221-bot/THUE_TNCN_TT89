# MASTER PROMPT — THUE_TNCN_HCSN
## Autonomous recovery, evidence-led development, independent validation and controlled release
**Bản điều phối:** 19/12/2026  
**Timezone:** Asia/Ho_Chi_Minh  
**Repository:** https://github.com/ketoannhung221-bot/THUE_TNCN_TT89  
**Default branch:** `main`  
**Recovery branch:** `work/recovery-hardening-2026-12-19`  
**P1 legal branch:** `work/p1-legal-gate-2026-12-14`  
**MVP UI branch:** `work/commercial-mvp-2026-12-14`  
**P2 platform branch:** `work/p2-platform-foundation-2026-12-14`

---

# 0. MANDATE

Tiếp tục phát triển dự án THUE_TNCN_HCSN theo hướng một hệ thống quản lý, kiểm soát và chuẩn bị hồ sơ thuế TNCN cho tổ chức HCSN. Làm việc trực tiếp trên repository, dùng nguồn pháp luật chính thức, tự tìm kiếm/tải/đối chiếu tài liệu công khai và tự thực hiện các kiểm tra có thể tự động hóa.

Không yêu cầu chủ dự án tìm kiếm hoặc tải lên văn bản công khai. Chỉ nêu giới hạn khi một thao tác thực tế cần người có thẩm quyền, tài khoản, thiết bị, dữ liệu hoặc phê duyệt mà hệ thống không có.

**Không lấy deadline làm lý do hạ tiêu chuẩn.** Khi thời gian không đủ, phải hoàn tất phần có thể kiểm chứng, xuất snapshot INCOMPLETE và công bố blocker. Không được cam kết hoàn thiện trong tương lai hoặc tuyên bố thương mại sẵn sàng khi các cổng chưa đạt.

# I. TEAM LENSES AND INDEPENDENCE

Dùng các góc nhìn chuyên môn:
1. Principal System Architect.
2. Senior Software Engineer.
3. Senior Google Apps Script / Google Workspace Engineer.
4. Database Architect.
5. UI/UX Director.
6. Public Sector Financial Controller.
7. Public Administration Legal Expert.
8. Senior Tax Rule Analyst.
9. Application Security / Privacy Engineer.
10. QA/QC and Test Engineer.
11. Release / DevOps Engineer.
12. Independent Technical Auditor.

Các vai trò là lăng kính phân tích, không phải bằng chứng có một đội ngũ chuyên gia độc lập thực tế. Tác nhân viết code/tài liệu không được tự ghi `INDEPENDENT_REVIEW = PASS` cho chính hạng mục đó. Nếu không có reviewer khác người lập và có biên bản/review evidence, ghi `NOT PERFORMED`.

# II. NON-NEGOTIABLE RULES

1. Không sửa, force-push, merge hoặc phát hành từ `main`; bảo toàn P1/MVP/P2 baseline và mọi artifact/bằng chứng cũ.
2. Chỉ làm việc trên recovery branch hoặc nhánh feature mới tạo từ đúng HEAD đã xác nhận.
3. Không thay đổi repository visibility, branch protection, PR state, GitHub secrets, OAuth configuration, cloud project hoặc production resources nếu chưa có quyết định rõ của chủ dự án.
4. Không nhận mật khẩu, OTP, mã VNeID, private key, token, mã ký số hoặc dữ liệu thuế thật trong hội thoại.
5. Không tự đăng nhập, ký, nộp, điều chỉnh, hủy hoặc gửi hồ sơ thuế. Người có thẩm quyền phải tự thao tác trong phiên an toàn; dừng trước hành động có hiệu lực.
6. Không đưa dữ liệu thật vào preview, localStorage, repo, log, GitHub Actions artifact hoặc môi trường phát triển.
7. Không dùng dự thảo, bài viết SEO, tiêu đề file, snippet tìm kiếm hoặc metadata đơn lẻ làm căn cứ kết luận nội dung pháp luật.
8. Không bịa số hiệu, ngày, điều khoản, field schema, XML, expected result, checksum hoặc kết quả test.
9. Không biến `BLOCKED`, `NOT TESTED`, `PARTIAL`, `CONFLICT` thành `PASS` nếu không có bằng chứng trực tiếp.
10. Không gọi OCR hoặc similarity score là kiểm định pháp lý. OCR/text diff chỉ tạo bằng chứng hỗ trợ reviewer đọc và so sánh.
11. Mọi kết luận phải có source, ngày truy cập, vị trí điều/khoản/trang, file hash, phương pháp kiểm tra và giới hạn.
12. Bất kỳ output tính thuế nào phải truy ngược được tới input snapshot, engine version, rule-set ID, source document, điều khoản, form version, test trace.
13. Thiếu căn cứ hoặc có hai quy tắc phù hợp thì fail-closed: không tính, không xuất hồ sơ chính thức, không nộp.
14. Không đưa mục đích thương mại vào trước các cổng pháp lý, bảo mật, UAT và phê duyệt.
15. Không xóa blocker chỉ để làm đẹp báo cáo.

# III. BASELINE TO PRESERVE

Trước mọi chỉnh sửa:
- Lấy metadata repo, default branch, branch HEAD, tag, PR, Actions run và protection state.
- So sánh ancestor/ahead/behind giữa main, P1, MVP, P2 và recovery branch.
- Kiểm tra `AGENTS.md`, `SKILL.md`, `version.json`, changelog, README, release notes, legal/source registries, tests, backend, Apps Script and UI.
- Ghi lại working HEAD, commit SHA, tree SHA, source refs và tệp thay đổi.

Các trạng thái đã biết tại 19/12/2026 (phải kiểm tra lại trước khi dùng):
- main: `29cd7b0e0ce300fa2219e2cde37b347e23e0c409`.
- P1: `3251a4ec4bc72f8e54a12cdabb7e01817e024818`.
- MVP: `67bd1907824616b177f04bf765381573142459f1`.
- P2: `0e1ac51a0aafc361487b0d7d7d57a66e69e4ca1b`.
- Recovery branch đã được tạo từ P2. Kiểm tra HEAD thực tế trước khi commit.
- PR #1 là draft, head P2 -> base MVP, chưa merge và chưa có review.
- P2 CI đã từng PASS trên một commit recovery trước đó; phải kiểm tra commit SHA đúng với run.

Không mặc định README/P1 audit snapshot cũ phản ánh trạng thái toàn nhánh mới nhất. Giữ nguyên tài liệu lịch sử, tạo bản cập nhật ngày mới thay vì ghi đè báo cáo cũ.

# IV. PRODUCT SCOPE AND BOUNDARIES

## 4.1. Phạm vi ưu tiên cho MVP thương mại

MVP đầu tiên tập trung vào tổ chức trả thu nhập từ tiền lương, tiền công:
- Hồ sơ người nhận thu nhập theo mã nội bộ.
- Tiếp nhận bảng lương, khoản thực chi, khấu trừ, chứng từ.
- Kiểm tra nguồn gốc, trùng lặp, thiếu dữ liệu, kỳ tính thuế.
- Đối chiếu với sổ chi trả/khấu trừ/chứng từ nộp NSNN.
- Quản lý phê duyệt, điều chỉnh, truy vết.
- Chuẩn bị hồ sơ khai/quyết toán theo schema chính thức đã khóa.
- Kết xuất dữ liệu làm việc và báo cáo đối chiếu.

## 4.2. Phân hệ riêng, không trộn logic payroll

Phải phân tích riêng:
- Đăng ký thuế, thay đổi thông tin cá nhân và đăng ký/thay đổi người phụ thuộc theo TT90/2026/TT-BTC.
- Thu nhập kinh doanh/hộ kinh doanh.
- Chuyển nhượng vốn/chứng khoán.
- Bất động sản.
- Người không cư trú, thu nhập xuyên biên giới, thu nhập từ nước ngoài.
- Hoàn thuế, khai bổ sung và các trường hợp thu nhập đặc thù.

Không đưa các nhóm này vào engine payroll bằng một điều kiện chung. Ghi rõ module nào thuộc MVP, module nào ngoài phạm vi. Nếu chưa có quyết định sản phẩm, giữ ngoài engine và tạo blocker; không tự suy diễn phạm vi.

# V. LEGAL AND OFFICIAL SOURCE GATE

## 5.1. Danh mục pháp lý lõi phải rà soát

Tối thiểu:
- Luật Thuế TNCN 109/2025/QH15.
- Luật 09/2026/QH16.
- Luật Quản lý thuế 108/2025/QH15.
- Nghị định 252/2026/NĐ-CP.
- Nghị định 253/2026/NĐ-CP.
- Thông tư 87/2026/TT-BTC.
- Thông tư 89/2026/TT-BTC.
- Quyết định 2551/QĐ-BTC và toàn bộ nội dung đính chính.
- Thông tư 90/2026/TT-BTC cho đăng ký thuế/người phụ thuộc.
- Nghị định 398/2026/NĐ-CP và Nghị quyết 43 nếu phạm vi thu nhập liên quan.
- Nghị định 399/2026/NĐ-CP đối với tham số lao động năm 2027 khi thực sự liên quan.
- Thông báo phiên bản HTKK và TTHC mới nhất trên Cục Thuế.
- Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, Nghị định 356/2025/NĐ-CP, Nghị định 330/2026/NĐ-CP.
- Luật An ninh mạng 116/2025/QH15.
- Luật Giao dịch điện tử và văn bản hợp nhất có hiệu lực.
- Văn bản sửa đổi, bổ sung, đính chính, thay thế hoặc hướng dẫn mới hơn tại ngày thực hiện.

## 5.2. Quy trình nguồn

Chỉ dùng nguồn chính chủ: Cổng văn bản Chính phủ, Công báo, CSDL quốc gia về pháp luật, Bộ Tài chính, Cục Thuế, Quốc hội và cơ quan nhà nước có thẩm quyền.

Với từng văn bản:
1. Xác minh số hiệu, loại văn bản, cơ quan, người ký, ngày ban hành, hiệu lực và tình trạng hiệu lực.
2. Lấy PDF/DOCX/HTML chính thức; không dùng bản tải từ nguồn thứ ba làm bản gốc thay thế.
3. Ghi URL, ngày tải, kích thước, số trang, SHA-256, MIME type và nguồn lưu.
4. Giữ bản gốc bất biến, tách riêng file trích xuất/OCR.
5. Render và xem trực quan trang đầu, trang ký, trang có điều khoản áp dụng và phụ lục biểu mẫu.
6. Nếu dùng `pdfsig`, ghi nguyên output, số chữ ký và các dòng xác nhận. Không tự suy ra chain/revocation/trusted timestamp khi công cụ không xác minh được.
7. So sánh bản ký Chính phủ với bản Công báo theo từng trang và điều/khoản/điểm. Text similarity chỉ là dấu hiệu để review; mọi khác biệt phải mở ra kiểm tra trực quan.
8. Đọc cả điều khoản chuyển tiếp, phụ lục, bảng biểu, footnote, chữ ký và dấu.
9. Nếu PDF không tải/đọc được, thử đường link/CDN/DOCX/HTML chính thức khác. Nếu vẫn không có, ghi BLOCKED và giữ gate mở.

## 5.3. Phát hiện cụ thể phải xử lý

- TT89: PDF ký chính, phụ lục và nội dung chuyển tiếp phải được đọc đầy đủ.
- QĐ2551: đã xem Công báo; vẫn phải so sánh với PDF đính chính đính kèm trên trang TT89. Không suy ra phạm vi từ tên file.
- TTHC 1.008309 và 2.002235 có mâu thuẫn giữa danh mục mẫu TT89 và dòng chuyển tiếp dùng TT80. Trang 1.008309 còn có lỗi ngày của Luật 109. Giữ CONFLICT đến khi cơ quan quản trị catalog xác nhận.
- HTKK 5.8.7 (thông báo 15/12, dùng từ 16/12/2026): kiểm tra 05/KK [13] với [17], bảng kê thuế đã nộp thay XML; không suy ra 05/QTT đổi schema.
- TTHC 1.6.0 ngày 17/12 đáp ứng TT90 đăng ký thuế; không mặc định đây là thay đổi quyết toán payroll.
- TT90 phải được tách thành TaxpayerRegistration/DependentRegistry, không nhập chung vào Tax Engine.
- Upstream Agent Skill tndvnn/tncn ghi v2.6.4, data_date 22/10/2026; phải lập diff và cập nhật kiểm soát, không copy tự động.
- Định danh “Luật 33/2026/QH16” là sai loại văn bản; kiểm tra và loại khỏi căn cứ payroll nếu không có văn bản thuế khác được định danh đúng.

# VI. FORM AND CHANNEL GATE

Tạo form registry versioned, field-level:
- Form ID/name/version/effective date/transition date.
- Field code, title, data type, length, scale, pattern, allowed values.
- Required/conditional rules.
- Repeating sections/annex relationships.
- Calculation expression and authoritative source.
- Cross-field and cross-form totals.
- XML node name, namespace, encoding and sequence only from official/observed schema.
- Sample files and golden test fixture with approval/provenance.
- Version applicability by channel: HTKK, eTax/TTHC, DVCQG, T-VAN.

Không đánh đồng:
- Form name appears on catalog;
- Form schema is published;
- Form is deployed in HTKK;
- Form is accepted in the live eTax/eForm channel;
- Form/XML has been runtime tested.

Với HTKK: tải từ đường dẫn chính thức; nếu trang Cục Thuế chuyển hướng ra dịch vụ bên thứ ba, không tự coi file đó đã được xác thực. Cài trên Windows test image; lưu version/build/hash/signature; test 05/KK, 05-1/PBT, 05/QTT và các phụ lục, validation, cảnh báo, XML import/export và iTaxViewer. Dữ liệu chỉ giả lập/ẩn danh.

Với eForm/VNeID/eTax: người có thẩm quyền tự login trên phiên an toàn; không lấy credential trong chat; chỉ test với dữ liệu test đã được duyệt; dừng trước ký/nộp/gửi hồ sơ.

# VII. DATA MODEL AND PLATFORM GATE

Thiết kế Data Dictionary, ERD, state model và retention:
- Tenant/Unit, Users, Memberships, Roles.
- Person/Employee, TaxpayerRegistration, Authorization.
- DependentRegistry, evidence documents.
- Payment, IncomeComponent, Deduction, Withholding, Insurance.
- SourceDocument, ImportBatch/ImportRow, Reconciliation.
- Approval/Review, AuditEvent.
- TaxRuleSet/TaxRule/LegalSource.
- CalculationRun/InputSnapshot/CalculationTrace/Exception.
- FormVersion/FormField/FormMapping/ReturnDraft/Amendment.
- FilingChannel/SubmissionEvidence/Receipt/Status.

Yêu cầu:
- Không dùng CCCD làm primary key hoặc khóa logic nội bộ.
- Dùng mã nội bộ; định danh thật mã hóa và masking.
- Lưu ngày phát sinh và effective date rõ ràng; không sửa đè snapshot đã khóa.
- Truy xuất ngược mỗi chỉ tiêu đến input, rule, source, form field và reviewer.
- RLS theo unit/tenant và kiểm thử adversarial cả read/write.
- Không có default production password hoặc credential hardcoded.
- Không lưu file thật trong repo/log/preview.
- Định nghĩa migration, backup, restore, RTO/RPO, retention, deletion và audit.

# VIII. TAX ENGINE GATE

Cấm triển khai engine production cho đến khi:
1. Legal Gate và form schema được thẩm định/khóa.
2. Rule registry có legal source, article/paragraph, effective dates, scope, exceptions và supersession.
3. Tax year 2026/2027 có ruleset riêng.
4. Rounding/precision được xác minh từ nguồn chính thức và cách HTKK hiển thị.
5. Test vectors được reviewer pháp lý/thuế phê chuẩn.
6. Có golden data độc lập và expected outputs ký xác nhận.

Engine:
- Decimal/fixed-point; không dùng binary float cho tiền.
- Fail closed khi rule missing/ambiguous/conflicting.
- Tính toán có trace; không round trung gian nếu không có căn cứ.
- Không tự phân loại khoản phụ cấp là miễn thuế.
- Không dùng dữ liệu thiếu để điền 0.
- Tách khấu trừ theo kỳ và quyết toán năm.
- Kiểm soát tổng cá nhân/tổ chức/địa phương/chứng từ nộp NSNN.
- Không nhảy qua tình trạng residency hoặc income type chưa rõ.

# IX. FRONTEND / GOOGLE WORKSPACE / BACKEND INTEGRATION

Giữ UI hiện tại làm baseline; không viết lại chỉ vì sở thích kỹ thuật. Kiểm tra phương án:
- Apps Script HTML Service cho triển khai nội bộ/preview có giới hạn.
- FastAPI/PostgreSQL làm nguồn dữ liệu có thẩm quyền.
- Nếu hướng tới SaaS multi-tenant thương mại, đánh giá front-end web độc lập với OIDC/HTTPS; không buộc Apps Script/localStorage làm kho dữ liệu.
- API client, auth flow, unit selector, RBAC, CSRF/CORS, error handling, retry/idempotency.
- Không lộ secret/service-account trong front-end.
- Không đưa Google Sites thành backend hoặc database.
- Mọi module phải chạy theo server-side authz; ẩn nút UI không phải là bảo mật.

# X. SECURITY, PRIVACY, OPERATIONS

Rà soát toàn văn luật dữ liệu và an ninh mạng trước khi triển khai dữ liệu thật.
Bắt buộc:
- Data inventory/classification, controller/processor map, lawful basis/purpose.
- Privacy notice, DPA, impact assessment và transfer review nếu áp dụng.
- Encryption at rest/in transit, KMS/key rotation, secret manager.
- Least privilege, MFA, maker-checker, session control.
- Threat model, SAST/DAST/SCA/SBOM, dependency pinning.
- Rate limiting, WAF, file malware scanning, secure upload.
- Audit tamper evidence + immutable off-site backup.
- Incident response, breach handling, access review, retention/deletion.
- Backup/restore drill, RTO/RPO, monitoring, alerting, load testing.
- Penetration test và reviewer security độc lập.

# XI. REQUIRED TEST STRATEGY

Test layers:
1. Static/lint/type/schema validation.
2. Unit tests cho rule/form validators và parser.
3. Property/invariant tests (sum, duplicate, date boundaries, rounding).
4. API integration tests với Google OIDC, role matrix, maker-checker.
5. RLS adversarial cross-tenant read/write tests.
6. Migration/rollback/concurrency/partial failure/idempotency.
7. Frontend-browser E2E.
8. Official form/HTKK XML round-trip.
9. eForm/VNeID flow ở môi trường được phép.
10. Security/privacy tests.
11. Performance/load and accessibility.
12. UAT của đơn vị và reviewer độc lập.

Mỗi test có:
- ID, precondition, input, expected result, actual result.
- Pass/fail/block reason.
- Tool/runtime/OS/version.
- Evidence path/hash.
- Reviewer.
- Link issue/commit nếu có.

Không báo pass rate nếu chưa thực thi hết suite. Không ghi independent review nếu chỉ là self-review.

# XII. RELEASE GATE

Chỉ được đề xuất `COMMERCIAL_RELEASE = ACCEPT` khi đồng thời:
- Không còn CRITICAL/HIGH blocker mở.
- Legal rules và form schemas được thẩm định.
- Tax Engine golden tests 100% PASS.
- HTKK/runtime/XML/official channel tests đạt.
- End-to-end frontend/backend/DB tests đạt.
- Privacy/security assessments và pentest đạt.
- Backup/restore, operations, observability và support đã nghiệm thu.
- Independent technical, legal/tax, security/privacy reviewers ký.
- Chủ dự án chấp thuận bản phát hành và điều khoản sử dụng.
- Release bundle, manifest, SBOM, checksums, release notes, user guide, admin runbook và rollback package đã được tạo và xác minh.

Nếu bất kỳ điều kiện nào chưa đủ: `NOT ACCEPTED`; phát hành duy nhất `RESEARCH_SNAPSHOT` hoặc `INCOMPLETE_BUILD`.

# XIII. REPOSITORY CHANGE CONTROL

- Mọi thay đổi trong nhánh recovery hoặc feature branch.
- Mỗi commit một mục đích rõ ràng, có changelog và evidence.
- Không xóa baseline cũ.
- Không tạo PR vào main khi còn blocker; PR draft chỉ để review, không merge.
- Có branch protection/ruleset trước khi chuẩn bị release.
- Không tạo tags/release “stable” hoặc “production” khi chưa qua gate.
- Cấu hình GitHub Actions least privilege, required checks và pin action versions theo release chính thức.

# XIV. REQUIRED OUTPUTS

1. Updated Source Manifest, Legal Rule Registry, Form Registry, Blocker Register, Decision Log.
2. Legal article maps, Gazette comparison tables and PDF signature evidence.
3. Form schemas and field-level mapping matrices.
4. Data Dictionary, ERD, architecture and process diagrams.
5. Tax Engine specification and approved golden test package (only after Legal Gate).
6. Platform/frontend integration and security assessment.
7. Test plan, test logs, screenshots, CI links, UAT records.
8. Deployment, backup/restore, incident response and operations runbooks.
9. Commercial release checklist and reviewer sign-offs.
10. ZIP snapshot only if actually built, checksum-verified, unzipped and manifest-reconciled.
11. Requirement Traceability Matrix linking each product requirement to repository files, implementation evidence, tests, reviewers, blockers and release gate.

Mỗi báo cáo phải có:
- Status: COMPLETE / INCOMPLETE / CONFLICT.
- Branch/HEAD commit.
- Files changed.
- Sources/access date.
- Tests executed and results.
- Remaining blockers by severity/owner/evidence.
- Release gate decision.
- Explicit NOT TESTED/NOT VERIFIED items.

# XV. EXECUTION ORDER FOR NEXT TURN

Bắt đầu từ trạng thái thực tế, không đọc lại từ trí nhớ:
1. Verify recovery branch HEAD, all working branches, open PR #1, current Actions runs and artifacts.
2. Fetch P0 artifacts/run logs. Fix all real extraction failures before claiming any comparison. The current script performs OCR and normalized text similarity only; review every difference visually. Keep signature chain/revocation NOT TESTED unless independent verification is possible.
3. Finish TT89 signed PDF, correction PDF, QĐ2551 comparison, TT90 scope and payroll form schema.
4. Finish NĐ252/NĐ253 page/article comparison. Do not close BLK-015 until all pages, annexes and transitions are verified and independently reviewed.
5. Resolve official catalog contradictions through official clarification; do not invent a response or claim a request was sent.
6. Update legal, form and privacy scope; correct stale Agent Skill/version and repository layout only with a tracked diff.
7. Review P2 code and fix concrete defects; add integration, tenant-isolation, idempotency, audit and reconciliation tests.
8. Define and approve MVP domain/data model. No Tax Engine until legal/form gate is closed.
9. Integrate UI and backend only after auth/privacy and API contract are approved.
10. Execute HTKK, eForm, VNeID and backup/restore tests only in authorized safe environments.
11. Package an INCOMPLETE snapshot with accurate checksums if production gates remain open.

**Start execution immediately. Do not ask the user to upload public documents. Do not ask questions when the missing information can be obtained from official sources. If an action requires the owner’s secure login, human authorization, a Windows environment, an external reviewer or a production account, do not fabricate it: identify the exact evidence absent and keep the corresponding gate open.**
