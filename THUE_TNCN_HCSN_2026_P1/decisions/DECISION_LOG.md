# Decision Log
| ID | Date | Decision | Status | Rationale |
|---|---|---|---|---|
| DEC-001 | 2026-12-14 | Do not modify `main`; create isolated branch `work/p1-legal-gate-2026-12-14` | EXECUTED | Preserve original repository branch |
| DEC-002 | 2026-12-14 | Keep P1 open; do not begin engine implementation | ACTIVE | Full legal texts, form schemas and rounding unresolved |
| DEC-003 | 2026-12-14 | Treat “Luật 33/2026/QH16” as identifier mismatch; official record is a National Assembly Resolution | PENDING_OWNER | Need intended document if user meant another instrument |
| DEC-004 | 2026-12-14 | Candidate progressive brackets remain DRAFT_NOT_APPROVED | ACTIVE | Derived from project skill summary; full text verification pending |
| DEC-005 | 2026-12-14 | Treat NĐ398 as separate business-income relief scope; do not apply to payroll by default | ACTIVE | Instrument title concerns NQ43 relief; detailed eligibility still pending |
| DEC-006 | 2026-12-14 | Treat NĐ399 as 2027 minimum wage input, not PIT rate rule | ACTIVE | Instrument title and effective date indicate labor minimum wage scope |
| DEC-007 | 2026-12-14 | Giữ hạn quyết toán năm 2026 của tổ chức tại 31/03/2027; phân biệt hạn cá nhân tại Điều 10(5)(c) NĐ252 | VERIFIED_PARTIAL | Đã kiểm tra trực tiếp trang 21–23 PDF ký NĐ252; toàn văn 133 trang vẫn mở |
| DEC-008 | 2026-12-14 | Ghi nhận 05/KK-TNCN TT89 và PL 05-1/PBT-KK-TNCN có lộ trình HTKK từ Q4/2026 | VERIFIED_PARTIAL | Hướng dẫn HTKK và TTHC 2.002235 là bằng chứng về biểu mẫu/quy trình, chưa đủ field schema |
| DEC-009 | 2026-12-14 | Không đóng P1.1 và không bắt đầu P2 | ACTIVE | Toàn văn NĐ252/NĐ253/TT89/QĐ2551 và schema các mẫu quyết toán chưa hoàn tất; independent review pending |

| DEC-010 | 2026-12-14 | Ghi nhận trực tiếp các trang đã kiểm tra của bản ký NĐ252/NĐ253 và nội dung đính chính QĐ2551; không đóng gate | ACTIVE | NĐ252/NĐ253 chưa đọc toàn văn; TT89 và phụ lục chưa đối chiếu toàn bộ; QĐ2551 chỉ hoàn tất phần nội dung đính chính tại khoản 5 Điều 99 |

| DEC-011 | 2026-12-14 | Tạo bảng điều khoản làm việc từ các trang bản ký đã trực tiếp kiểm tra của NĐ252 và NĐ253; tiếp tục giữ gate mở | ACTIVE | Bảng có lưu vị trí điều/khoản và phạm vi đã xem; chưa đọc toàn văn, chưa kiểm tra hết ngoại lệ, chưa có thẩm định độc lập |

| DEC-012 | 2026-12-14 | Giữ Step 1 IN PROGRESS; chưa chuyển sang Step 2 TT89/QĐ2551 vì chưa đọc toàn văn NĐ252/NĐ253, chưa bóc đủ Điều 67(4), chưa đối chiếu nội dung bản ký Công báo theo từng trang | ACTIVE | Đã xem bổ sung Điều 10–12 NĐ252 và Điều 47–51, 66–70 NĐ253; metadata Công báo 401/402 khớp nhưng tệp Công báo không trích xuất được để so sánh nội dung từng chữ. P2, Tax Engine, XML và đóng gate tiếp tục bị cấm |

| DEC-013 | 2026-12-14 | Đã bóc đủ cấu trúc Điều 67 khoản 4 điểm a–d từ bản PDF ký NĐ253 trên Cổng TTĐT Chính phủ; lưu thành tài liệu riêng; chưa xác nhận đồng nhất với bản ký Công báo và chưa đóng P1 | ACTIVE | Điều 67(4) đã đọc trực tiếp ở trang in 55–56; BLK-015 vẫn OPEN do PDF/DOCX Công báo chưa đọc được để so sánh nội dung từng chữ; các điều viện dẫn 56, 57 và phần còn lại của hai Nghị định còn phải rà soát |


| DEC-014 | 2026-12-14 | Bóc tách Điều 56(1)–(6), Điều 57(1)–(7) NĐ253 và ánh xạ viện dẫn tại Điều 67(4)(b),(c); tiếp tục giữ P1 mở | ACTIVE | Đã xem trực tiếp trang in 44–48 của PDF ký Chính phủ; lưu ma trận trường hợp và dữ liệu cần phân loại. Chưa đối chiếu PDF/DOCX Công báo và chưa rà soát toàn văn NĐ252/NĐ253; reviewer độc lập chưa thực hiện |


| DEC-014 | 2026-12-14 | Ghi nhận đã truy cập/tải được PDF và DOCX Công báo chính thức của NĐ252 (Công báo 401) và NĐ253 (Công báo 402); bổ sung bóc tách các viện dẫn Điều 56(2),(3),(5) và Điều 57(5)(b),(d), 57(6)(c),(d),(đ) của NĐ253 | ACTIVE | Các tệp Công báo hiện đã truy cập được qua CDN chính thức; tuy nhiên chưa hoàn thành so sánh từng trang với PDF ký Chính phủ. Điều 56–57 được đọc trực tiếp trên PDF ký Chính phủ trang in 43–48. BLK-015 tiếp tục OPEN; toàn văn hai Nghị định và thẩm định độc lập còn thiếu. |


| DEC-015 | 2026-12-14 | Tạo bảng trạng thái cho từng điều của NĐ252/NĐ253 và kiểm tra chéo Article Map, Source Manifest, Blocker Register, Decision Log | ACTIVE | Đã lập 146 dòng trạng thái (NĐ252: 76 điều; NĐ253: 70 điều), trong đó 35 điều VERIFIED_PARTIAL và 111 điều OPEN; chưa có điều nào VERIFIED đầy đủ. Tài liệu kiểm tra nhất quán ghi rõ BLK-015 vẫn OPEN, NĐ252 chưa so sánh được 0/133 trang do lỗi công cụ PDF, NĐ253 đang chờ kết quả; không chuyển P2/Tax Engine/XML/eTax. |


| DEC-016 | 2026-12-14 | Ghi nhận thử đối chiếu từng trang bản Công báo và bản ký Chính phủ của NĐ252/NĐ253 nhưng chưa thể thực hiện do công cụ đọc PDF lỗi/không render | ACTIVE | NĐ252: 0/133 trang được so sánh; NĐ253: chỉ đọc được trang đầu PDF Công báo, không đọc được PDF ký Chính phủ trong phiên so sánh, 0/61 trang được so sánh. Không suy ra đồng nhất từ metadata; BLK-015 tiếp tục OPEN. |


| DEC-017 | 2026-12-14 | Thay phương pháp đọc PDF bằng quy trình trích xuất độc lập có thể tái lập | ACTIVE | Đã thêm tools/compare_official_decrees.py và workflow .github/workflows/official-decree-compare.yml trên branch. Script tải 4 nguồn PDF/DOCX chính thức, lưu SHA-256, trích xuất PDF bằng pypdf, OCR trang ít text bằng Tesseract vie+eng, trích DOCX bằng python-docx, so sánh từng trang và xuất artifact. Workflow chưa được xác nhận chạy; chưa có kết quả hoặc biên bản so sánh thực tế. BLK-015 giữ OPEN. |

| DEC-018 | 2026-12-19 | Cập nhật baseline HTKK lên 5.8.7; giữ riêng phạm vi kiểm tra 05/KK-TNCN TT89 và bảng kê thuế nộp thay; không suy ra schema 05/QTT thay đổi | ACTIVE | Thông báo Cục Thuế ngày 15/12/2026 xác định sử dụng từ 16/12/2026, chuyển kiểm tra [13]=[17] của PL 05-1/PBT-KK thành cảnh báo vàng và cập nhật xuất XML bảng kê thuế nộp thay. Chưa kiểm thử bộ cài Windows, chưa hash/signature verification, chưa UAT. TTHC 1.6.0 ngày 17/12/2026 gắn TT90/2026 về đăng ký thuế, không được dùng làm bằng chứng đổi schema 05/QTT. |

| DEC-019 | 2026-12-19 | Bổ sung TT90/2026/TT-BTC vào nguồn pháp lý liên quan và tách nghiệp vụ đăng ký thuế/người phụ thuộc khỏi Tax Engine | ACTIVE | Bản ký Chính phủ có 196 trang; đã rà soát có mục tiêu Điều 4, 5, 21, 22, 23 và mẫu 20-ĐKT. Cơ quan chi trả thu nhập có luồng đăng ký/thay đổi thông tin theo ủy quyền, hồ sơ 05-ĐKT-TH và 20-ĐKT-TH; prototype chưa triển khai. Cần quyết định rõ module này thuộc MVP hay ngoài phạm vi; mọi dữ liệu định danh thật phải được bảo vệ riêng. |

| DEC-020 | 2026-12-19 | Giữ OPEN/CONFLICT đối với catalog TTHC 1.008309 và 2.002235; không suy ra rollout biểu mẫu từ danh sách mẫu hiển thị | ACTIVE | Trang 1.008309 và 2.002235 đều liệt kê mẫu TT89 nhưng vẫn nêu giai đoạn chuyển tiếp dùng biểu mẫu TT80 theo Điều 99(2) TT89. Trang 1.008309 ghi sai ngày Luật 109/2025/QH15 thành 10/12/2026 trong khi metadata Chính phủ ghi 10/12/2025. Cần xác nhận rollout từng thủ tục/kênh qua cơ quan quản trị catalog; không khóa schema sản xuất chỉ từ nội dung trang web. |

| DEC-021 | 2026-12-19 | Đưa bảo vệ dữ liệu cá nhân và an ninh mạng thành cổng bắt buộc trước khi nạp dữ liệu thật hoặc phát hành SaaS | ACTIVE | Ghi nhận Luật 91/2025/QH15, NĐ356/2025/NĐ-CP, NĐ330/2026/NĐ-CP, Luật 116/2025/QH15 và VBHN 154/2026/VBHN-LQ-VPQH trong Source Manifest. Chưa đọc/đối chiếu toàn văn, chưa kết luận chi tiết phạm vi áp dụng; cần đánh giá vai trò controller/processor, impact assessment, DPA, lưu trữ/chuyển dữ liệu, quyền chủ thể, sự cố, pentest và security sign-off. |
