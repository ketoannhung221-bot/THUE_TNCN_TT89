# P1 Audit Report — Legal Rule Registry & Tax Engine
**Ngày kiểm tra:** 14/12/2026  
**Repository:** https://github.com/ketoannhung221-bot/THUE_TNCN_TT89  
**Nhánh làm việc:** `work/p1-legal-gate-2026-12-14`  
**Base commit:** `29cd7b0e0ce300fa2219e2cde37b347e23e0c409`  
**Reviewer độc lập:** NOT PERFORMED

## 1. Kết luận điều hành
P1 chưa đủ điều kiện đóng. Có thể lập bộ registry và đặc tả ở trạng thái có kiểm soát, nhưng chưa được chuyển sang lập trình Tax Engine. Lý do chính: chưa đối chiếu toàn văn và hiệu lực từng điều khoản của toàn bộ văn bản được yêu cầu; chưa khóa field schema của bộ mẫu quyết toán; chưa xác định chính xác chính sách làm tròn.

## 2. Hiện trạng repository kế thừa
- Nhánh mặc định `main`; repository có 2 commit được ghi nhận, mới nhất 09/12/2026.
- `README.md` chỉ chứa tên dự án.
- `SKILL.md` ghi v2.6.4, data_date 22/10/2026.
- `version.json` cũng ghi v2.6.4 / 2026-10-22.
- Các tệp tham chiếu tồn tại ở thư mục gốc: `van-ban-va-hieu-luc-2026.md`, `lich-han-nop-2026-2027.md`, `quyet-toan-thue.md`, `tong-quan-thue.md`, `vi-du-hoi-dap-mau.md`, `quy-trinh-tu-cap-nhat-luat.md`, `changelog.md`.
- `AGENTS.md` đang mô tả đường dẫn `references/` và `scripts/kiem-tra-cap-nhat.sh`, nhưng các đường dẫn này không tồn tại ở vị trí được khai báo trên `main`.
- Không tìm thấy `pyproject.toml`, `requirements.txt`, mã nguồn engine, hoặc dấu vết RC 0.2.0/P1 artifacts trong các truy vấn GitHub đã thực hiện. Không kết luận rằng chúng không tồn tại ở mọi nhánh; chỉ xác nhận chưa tìm thấy trên main qua kiểm tra này.

## 3. Kết quả pháp lý sơ bộ
| Văn bản | Kết quả metadata | Phạm vi sơ bộ | Trạng thái |
|---|---|---|---|
| Luật 109/2025/QH15 | 10/12/2025; hiệu lực 01/07/2026 | Đã đọc 15 trang toàn văn từ bản Chính phủ lưu trữ; Điều 8-11, 29 đã map sơ bộ; chờ so sánh bản ký Công báo | VERIFIED_PARTIAL |
| Luật 09/2026/QH16 | 24/04/2026; hiệu lực cùng ngày | Sửa một số luật thuế; phải đọc chính xác điều khoản sửa Luật TNCN | VERIFIED_PARTIAL |
| “Luật 33/2026/QH16” | Công báo ghi là Nghị quyết 33/2026/QH16, 03/08/2026 | Bổ nhiệm Bộ trưởng Bộ Nội vụ; không phải căn cứ TNCN theo tên và trích yếu công bố | CONFLICT / IDENTIFIER_MISMATCH |
| NĐ 253/2026/NĐ-CP | 30/06/2026; hiệu lực 01/07/2026 | Hướng dẫn Luật TNCN | VERIFIED_PARTIAL |
| NĐ 252/2026/NĐ-CP | 30/06/2026; hiệu lực 01/07/2026 | Quản lý thuế, thủ tục và thời hạn | VERIFIED_PARTIAL |
| TT 87/2026/TT-BTC | 30/06/2026; hiệu lực 01/07/2026 | Hướng dẫn Luật TNCN/NĐ253 | VERIFIED_PARTIAL |
| TT 89/2026/TT-BTC | 30/06/2026; hiệu lực 01/07/2026 | Quản lý thuế, biểu mẫu | VERIFIED_PARTIAL |
| QĐ 2551/QĐ-BTC | 15/09/2026; hiệu lực cùng ngày | Đính chính TT89; Cục Thuế xác nhận đính chính khoản 5 Điều 99, liên quan một số mẫu CNKD và xổ số; chưa thấy nêu 05/QTT | VERIFIED_PARTIAL |
| NĐ 398/2026/NĐ-CP | 29/10/2026; hiệu lực cùng ngày | Hướng dẫn NQ43 về giảm thuế; cần tách phần thu nhập kinh doanh khỏi tiền lương | VERIFIED_PARTIAL |
| NĐ 399/2026/NĐ-CP | 02/11/2026; hiệu lực 01/01/2027 | Lương tối thiểu cho người lao động theo HĐLĐ; tham số lao động/BHTN năm 2027, không phải biểu thuế TNCN | VERIFIED_PARTIAL |

**Giới hạn:** VERIFIED_PARTIAL chỉ xác nhận metadata và một phần thông tin từ trang chính thức/nguồn đã nêu; không đồng nghĩa đã đọc toàn văn.

## 4. Biểu mẫu
Cổng Dịch vụ công Thuế liệt kê 05/QTT-TNCN và 3 phụ lục 05-1/BK-QTT-TNCN, 05-2/BK-QTT-TNCN, 05-3/BK-QTT-TNCN. Cổng ghi cơ chế chuyển tiếp dùng biểu mẫu TT80 cho đến khi triển khai theo khoản 2 Điều 99 TT89. Cục Thuế thông báo HTKK 5.8.6 đáp ứng TT89, trong đó có 05/QTT-TNCN, áp dụng từ 28/11/2026. Chưa đủ căn cứ khóa version và field schema của cả 4 biểu mẫu.

QĐ2551 được Cục Thuế thông tin là đính chính khoản 5 Điều 99 TT89, thay một số mẫu CNKD/XSBHĐC. Nội dung thông báo không nêu mẫu 05/QTT và 3 phụ lục; vì vậy chưa có bằng chứng rằng QĐ2551 sửa bộ biểu mẫu quyết toán lương. Kết luận này chỉ giới hạn theo thông báo Cục Thuế, cần đối chiếu bản đính chính ký chính thức trước khi khóa.

05/KK-TNCN: chưa xác minh bản mẫu, chỉ tiêu và phụ lục liên quan trong lượt này.

## 5. Tách kỳ 2026/2027
- Năm 2026: bộ quy tắc tính thuế theo Luật109 và văn bản hướng dẫn, chỉ đưa vào engine sau khi xác nhận điều khoản áp dụng theo kỳ tính thuế.
- Năm 2027: phải tạo ruleset riêng; rà soát NĐ399 có hiệu lực 01/01/2027 và văn bản thay đổi giảm trừ, bảo hiểm, biểu mẫu nếu có.
- NĐ398 liên quan NQ43 về giảm thuế; không mặc định áp dụng cho tiền lương. Phải kiểm tra đối tượng và thu nhập được giảm trước khi thiết kế logic.
- Không đưa NĐ399 vào công thức PIT trực tiếp; chỉ xem xét tham số tiền lương tối thiểu/BHTN nếu thuộc nghiệp vụ.

## 6. Rủi ro P1
1. Chưa đọc toàn văn tất cả văn bản gốc trong danh sách.
2. Số hiệu “Luật 33/2026/QH16” không khớp loại văn bản công bố.
3. Form field schema chưa đối chiếu trực tiếp phụ lục TT89 và bản triển khai HTKK.
4. Chưa khóa chính sách làm tròn theo văn bản/định dạng kê khai.
5. Chưa kiểm tra dữ liệu thực tế từ đơn vị HCSN; không được dùng dữ liệu cá nhân thật ở P1.
6. Chưa có reviewer độc lập.

## 7. Quyết định cổng
**P1 = BLOCKED / IN PROGRESS.**  
Không chuyển P2, không viết mã engine, không xuất XML/eTax, không gọi đây là hệ thống hoàn chỉnh.

## 8. Hạn liên quan
Hạn quyết toán năm 2026 của tổ chức trả thu nhập **đã được xác nhận là 31/03/2027** theo NĐ 252/2026/NĐ-CP Điều 10 khoản 5 điểm a, kết hợp NĐ 253/2026/NĐ-CP Điều 51 khoản 1. Mốc này được xác nhận theo điều khoản và được ghi nhận vào legal-rule registry; việc khóa production vẫn phụ thuộc các blocker toàn văn, biểu mẫu, làm tròn và reviewer độc lập.


## 9. Cập nhật rà soát pháp lý và biểu mẫu ngày 14/12/2026
- Đã đọc trực tiếp Điều 10 NĐ252 trên bản PDF ký chính thức: hạn quyết toán chung là ngày cuối cùng tháng thứ ba; cá nhân trực tiếp quyết toán tiền lương, tiền công có thời hạn riêng ở tháng thứ tư.
- Đã đối chiếu với Điều 51 NĐ253 được Cổng TTĐT Chính phủ công bố: tổ chức trả thu nhập có trách nhiệm quyết toán năm.
- Luật 09/2026/QH16 đã được xem đủ 02 trang: Điều 1 sửa quy định về ngưỡng doanh thu thu nhập kinh doanh; không phải sửa biểu thuế lương, tiền công.
- TT89: nguồn giải thích chính thức xác nhận bỏ kỳ khai tháng đối với 05/KK-TNCN; thông báo GDT xác nhận HTKK 5.8.6 hỗ trợ 05/QTT-TNCN từ 28/11/2026. Chưa xác nhận schema của các phụ lục 05-1/05-2/05-3 hoặc schema 05/KK.
- Chi tiết bằng chứng, giới hạn và việc còn thiếu tại `audit/P1_LEGAL_FORM_REVIEW_2026-12-14.md`.


### Cập nhật đọc toàn văn Luật 109 và TT87
- Luật 109: đã đọc đủ 15 trang bản toàn văn do máy chủ Chính phủ lưu trữ; đã map các Điều 3, 8, 9, 10, 11, 29 cho phạm vi tiền lương, tiền công. Do bản đọc được nằm trong thư mục `duthaovbpl`, vẫn phải so sánh với bản ký tại Công báo trước khi đóng BLK-001.
- TT87: đã đọc đủ 06 trang bản ký; đã map Điều 3 về ngưỡng thu nhập người phụ thuộc, Điều 4 về hồ sơ chứng minh và lưu trữ, Điều 6 về hiệu lực áp dụng kỳ tính thuế 2026.
- Legal registry đã cập nhật biểu thuế 5 bậc, mức giảm trừ 15,5 triệu/6,2 triệu và ngưỡng thu nhập người phụ thuộc 3 triệu/tháng ở trạng thái chưa được phê duyệt production.
