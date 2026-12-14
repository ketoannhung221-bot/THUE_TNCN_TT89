# SNAPSHOT HỒ SƠ P1 — 14/12/2026

## Định danh snapshot
- Repository: https://github.com/ketoannhung221-bot/THUE_TNCN_TT89
- Branch: `work/p1-legal-gate-2026-12-14`
- Commit nền trước cập nhật phiếu snapshot: `aca6f0ff8dc647f407aaef727aa37ec4e475aa73`
- Base commit của main: `29cd7b0e0ce300fa2219e2cde37b347e23e0c409`
- So sánh Git tại commit nền gần nhất: branch ahead 86 commits, behind 0; main không bị sửa/merge.
- ZIP tự sinh từ GitHub branch: https://github.com/ketoannhung221-bot/THUE_TNCN_TT89/archive/refs/heads/work/p1-legal-gate-2026-12-14.zip

## Nội dung bổ sung trong đợt tiếp tục
- `audit/ARTICLE_67_4_ND253_EXTRACT_2026-12-14.md`: bóc Điều 67(4)(a)–(d) từ PDF ký Chính phủ.
- `audit/ARTICLE_56_57_CROSS_REFERENCE_ND253_2026-12-14.md`: bóc Điều 56(2),(3),(5) và Điều 57(5)(b),(d), 57(6)(c),(d),(đ).
- `audit/DECREE_252_253_ARTICLE_MAP_2026-12-14.md`: bổ sung phân tích viện dẫn Điều 56, 57.
- `audit/ARTICLE_COVERAGE_STATUS_2026-12-14.csv`: 146 dòng, gồm 76 điều NĐ252 và 70 điều NĐ253.
- `audit/CONSISTENCY_CHECK_ARTICLE_SOURCE_BLOCKER_DECISION_2026-12-14.md`: kiểm tra chéo Article Map, Source Manifest, Blocker Register và Decision Log.
- `audit/INDEPENDENT_REVIEW_PACKAGE_ND252_ND253_2026-12-14.md`: hồ sơ bàn giao reviewer pháp lý và nghiệp vụ thuế độc lập.
- `audit/SOURCE_MANIFEST.csv`: ghi nhận URL PDF/DOCX Công báo chính thức của cả hai nghị định và các lần thử đối chiếu.
- `audit/BLOCKER_REGISTER.csv`, `decisions/DECISION_LOG.md`: cập nhật BLK-004, BLK-015 và DEC-014 đến DEC-017.
- `tools/compare_official_decrees.py`: công cụ tải 4 tệp PDF/DOCX chính thức, trích xuất PDF bằng pypdf, OCR trang thiếu text bằng Tesseract tiếng Việt, trích DOCX và so sánh văn bản từng trang.
- `.github/workflows/official-decree-compare.yml`: workflow tự chạy trên nhánh audit và lưu artifact so sánh.

## Trạng thái rà soát từng điều
| Văn bản | Tổng số điều | VERIFIED_PARTIAL | OPEN | VERIFIED |
|---|---:|---:|---:|---:|
| NĐ252/2026/NĐ-CP | 76 | 4 | 72 | 0 |
| NĐ253/2026/NĐ-CP | 70 | 31 | 39 | 0 |
| Tổng | 146 | 35 | 111 | 0 |

VERIFIED_PARTIAL chỉ phản ánh các điều có một phần bằng chứng/trang đã đọc; không xác nhận đã đọc toàn bộ điều.

## Đối chiếu bản ký Công báo với PDF ký Chính phủ
- Đã tìm được và truy cập PDF/DOCX Công báo số 401 của NĐ252 (133 trang) và số 402 của NĐ253 (61 trang) qua CDN chính thức.
- NĐ252: đã thử đối chiếu nhưng công cụ đọc PDF lỗi; 0/133 trang so sánh được.
- NĐ253: phiên đối chiếu đọc được trang đầu PDF Công báo; không đọc được PDF ký Chính phủ trong phiên; 0/61 trang so sánh được.
- Các trang PDF ký Chính phủ của NĐ253 (trang in 43–48, 55–56) đã được xem riêng trong phiên web để bóc Điều 56, 57 và 67(4); việc đó không thay thế đối chiếu song song hai bản.
- Đã tạo GitHub Actions run `49318182032`; tại lần kiểm tra gần nhất, bước tải/trích xuất/so sánh đang chạy. Chưa có kết quả hoặc artifact hoàn tất.
- BLK-015 tiếp tục OPEN. Không kết luận hai bản đồng nhất từ metadata.

## Trạng thái pháp lý và quyết định
- Điều 67(4)(a)–(d) đã được bóc từ bản PDF ký Chính phủ; các dẫn chiếu chéo được lập thành hồ sơ riêng.
- Rà soát toàn văn NĐ252 và NĐ253 chưa hoàn tất.
- Reviewer pháp lý độc lập và reviewer nghiệp vụ thuế độc lập chưa ký xác nhận.
- P1: IN PROGRESS / BLOCKED. Chưa đủ điều kiện chuyển Step 2 TT89/QĐ2551.
- Không triển khai P2, Tax Engine, XML/eTax; không merge vào main.

## Giới hạn snapshot
Đây là snapshot hồ sơ nghiên cứu trên branch, không phải bản phát hành phần mềm, không phải bản production và không phải phê duyệt pháp lý. ZIP do GitHub tạo từ branch, chưa được tải về và kiểm tra checksum độc lập. Workflow trích xuất mới chưa hoàn tất tại thời điểm cập nhật snapshot.

## Hạn quyết toán cần giữ riêng
Hạn quyết toán năm 2026 của tổ chức trả thu nhập: **31/03/2027**, theo Điều 10 khoản 5 điểm a NĐ252. Không gộp với hạn quyết toán của cá nhân theo điểm c.
