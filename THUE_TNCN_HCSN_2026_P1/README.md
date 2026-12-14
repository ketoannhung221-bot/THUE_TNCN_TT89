# THUE_TNCN_HCSN_2026 — P1 Legal Gate
**Work branch:** `work/p1-legal-gate-2026-12-14`  
**Base:** `main` tại thời điểm tạo nhánh 14/12/2026  
**Trạng thái:** P1 IN PROGRESS — NOT APPROVED

## Phạm vi
Bộ hồ sơ kiểm toán pháp lý và đặc tả sơ bộ cho hệ thống TNCN của đơn vị HCSN. Đây là bản làm việc độc lập, không thay thế repository gốc, không ghi dữ liệu thật và không chứa mã tính thuế production.

## Kết quả trạng thái
- Repository gốc là bộ Agent Skill/tài liệu tham khảo, chưa có bằng chứng về ứng dụng full-stack.
- Tài liệu tham chiếu hiện đang đặt ở thư mục gốc, trong khi AGENTS.md trỏ đến `references/`.
- Phiên bản skill hiện ghi v2.6.4, data_date 2026-10-22.
- Các văn bản được tra cứu metadata từ nguồn chính thức; phần lớn PDF chưa được đọc/đối chiếu toàn văn trong lượt này.
- Biểu mẫu 05/QTT và 3 phụ lục được nhận diện; field mapping chưa khóa.
- Không lập trình Tax Engine ở P1.

## Trạng thái nghiệm thu
- TECHNICAL_COMPLETE: NO
- LEGAL_REVIEW_COMPLETE: NO
- QA_REVIEW_COMPLETE: NO — independent review not performed
- OWNER_APPROVAL_PENDING: YES
- PRODUCTION_READY: NO

## Cách đọc
1. `audit/P1_AUDIT_REPORT.md`
2. `audit/BLOCKER_REGISTER.csv`
3. `audit/SOURCE_MANIFEST.csv`
4. `registry/legal-rule-registry.json`
5. `registry/form-registry.csv`
6. `registry/data-dictionary.md`
7. `spec/tax-engine-specification.md`
8. `tests/test-vectors.json` và `tests/test-results.md`

Không sử dụng các giá trị DRAFT_NOT_APPROVED làm tham số tính thuế thật.
