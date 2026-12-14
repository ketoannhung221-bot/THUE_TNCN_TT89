# KIỂM TRA TÍNH NHẤT QUÁN HỒ SƠ P1 — NĐ252/NĐ253

Ngày kiểm tra: 14/12/2026  
Phạm vi: Article Map, Article Coverage Status, Source Manifest, Blocker Register, Decision Log.

## 1. Kết quả đối chiếu trạng thái

| Hồ sơ | Nội dung đối chiếu | Kết quả |
|---|---|---|
| Article Map | Ghi các điều/khoản đã xem trực tiếp và giới hạn của từng tranche | Có cập nhật các viện dẫn Điều 56, 57 NĐ253; vẫn chỉ là bản làm việc, chưa toàn văn |
| Article Coverage Status | Có 76 dòng điều NĐ252 và 70 dòng điều NĐ253 | 146/146 điều có trạng thái; không có điều nào được đánh VERIFIED đầy đủ |
| Source Manifest | Có nguồn bản ký Chính phủ, trang Công báo, PDF/DOCX Công báo và trang đã xem | SRC-033–036 ghi nhận 4 tệp Công báo đã truy cập; SRC-037 ghi nhận trang 43–48 NĐ253; SRC-038/039 ghi nhận điều cuối của từng Nghị định |
| Blocker Register | Đối chiếu blocker với bằng chứng mới | BLK-004 vẫn VERIFIED_PARTIAL; BLK-015 OPEN vì chưa so sánh từng trang; các blocker khác giữ trạng thái cũ |
| Decision Log | Quyết định có khớp với bằng chứng và blocker không | DEC-014 ACTIVE; không có quyết định đóng gate hoặc chuyển P2 |

## 2. Bảng bao phủ từng điều

| Văn bản | Tổng số điều | VERIFIED_PARTIAL có bằng chứng cấp điều | OPEN | VERIFIED |
|---|---:|---:|---:|---:|
| NĐ252/2026/NĐ-CP | 76 | 4 | 72 | 0 |
| NĐ253/2026/NĐ-CP | 70 | 31 | 39 | 0 |
| **Tổng** | **146** | **35** | **111** | **0** |

Giải thích:
- NĐ252: Article Map hiện ghi nhận điều 6, 10, 11, 12 ở mức VERIFIED_PARTIAL; các điều khác được để OPEN do chưa có bằng chứng cấp điều được đăng ký trong Article Map. Điều 76 là điều cuối, xác nhận từ trang cuối PDF ký.
- NĐ253: Article Map ghi nhận các điều 4–8, 17, 26–39, 47–51, 64, 66–70 ở mức VERIFIED_PARTIAL; các điều khác để OPEN. Điều 70 là điều cuối của Nghị định theo cấu trúc đã ghi nhận trong hồ sơ.
- VERIFIED_PARTIAL không có nghĩa là đã đọc toàn bộ điều; các khoản/điểm, ngoại lệ, phụ lục và điều kiện chưa được ghi nhận vẫn cần rà soát.

## 3. Đối chiếu các dẫn chiếu chéo trọng yếu

1. Điều 67(4)(b) NĐ253 ↔ Điều 56(2), (3), (5): Article Map và tài liệu bóc tách viện dẫn cùng ghi nhận các nhánh khấu trừ chứng khoán, tổ chức nhận vốn góp khai/nộp thay, và nghĩa vụ thuế trước khi thay đổi danh sách thành viên/cổ đông.
2. Điều 67(4)(c) NĐ253 ↔ Điều 57(5)(b), (d), Điều 57(6)(c), (d), (đ): Article Map và tài liệu bóc tách cùng ghi nhận các nhánh bên mua nộp thuế thay, góp vốn bằng bất động sản, xử lý tài sản bảo đảm, chuyển nhượng thanh toán nợ và thi hành án.
3. Cách diễn giải thống nhất: các dẫn chiếu phân định chủ thể và thời điểm thực hiện nghĩa vụ; không tự động tạo miễn thuế.

## 4. Sai khác/điểm cần giữ mở

- Tệp PDF/DOCX Công báo của cả hai nghị định hiện truy cập được qua CDN chính thức. Thử nghiệm đối chiếu NĐ252: 0/133 trang được so sánh do công cụ đọc PDF lỗi. Thử nghiệm NĐ253: chỉ đọc được trang đầu PDF Công báo, không đọc được PDF ký Chính phủ trong phiên so sánh; 0/61 trang được so sánh. Không được ghi nhận “đồng nhất” hoặc đóng BLK-015.
- Nguồn SRC-031/032 đã được cập nhật lại để không còn mô tả lỗi thời rằng không truy cập được tệp Công báo; SRC-033–036 lưu URL chính thức từng định dạng.
- Bảng Article Coverage là bảng kiểm soát độ bao phủ, không thay thế việc đọc từng điều. 111 điều OPEN cần được xử lý theo thứ tự ưu tiên và có nguồn/trang cụ thể.
- Các trạng thái VERIFIED_PARTIAL cần được reviewer kiểm tra lại, không coi là phê duyệt pháp lý.

## 5. Kết luận kiểm soát

- Tính nhất quán giữa bốn hồ sơ được cập nhật về mặt tham chiếu: Article Map ↔ Source Manifest ↔ Blocker Register ↔ Decision Log.
- Chưa đạt tính đầy đủ pháp lý: chưa đối chiếu từng trang bản Công báo; chưa rà soát toàn văn hai nghị định; chưa có reviewer độc lập.
- P1 tiếp tục IN PROGRESS. Không chuyển Step 2 TT89/QĐ2551, không triển khai P2, Tax Engine, XML/eTax, không merge vào main.

**Hạn quyết toán năm 2026 của tổ chức trả thu nhập:** 31/03/2027 theo Điều 10 khoản 5 điểm a NĐ252; giữ tách biệt với hạn quyết toán của cá nhân tại điểm c.

**Disclaimer:** Hồ sơ nghiên cứu tham khảo, không thay thế ý kiến thẩm định pháp lý và nghiệp vụ thuế của người có thẩm quyền.
