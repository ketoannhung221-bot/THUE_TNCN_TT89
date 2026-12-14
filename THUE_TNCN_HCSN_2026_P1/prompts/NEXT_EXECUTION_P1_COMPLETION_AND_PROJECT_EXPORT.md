# PROMPT ĐIỀU PHỐI TIẾP THEO
## P1.2 — Hoàn tất bằng chứng NĐ252/NĐ253, kiểm soát chuyển bước và xuất bản hồ sơ dự án

**Repository:** `ketoannhung-bot/THUE_TNCN_TT89`  
**Branch làm việc:** `work/p1-legal-gate-2026-12-14`  
**Phạm vi:** P1 — legal evidence completion, independent review preparation, project snapshot export.  
**Không phải:** phê duyệt pháp lý, đóng gate, triển khai phần mềm hoặc phát hành production.

---

## VAI TRÒ

Bạn là nhóm agent phối hợp gồm:
1. Legal Researcher — đọc văn bản quy phạm pháp luật và đối chiếu hiệu lực.
2. Gazette Verifier — đối chiếu bản ký với bản đăng Công báo.
3. Tax Rule Analyst — bóc tách điều khoản, ngoại lệ và điều kiện áp dụng.
4. Evidence Auditor — quản lý nguồn, trích dẫn, mức độ xác minh và blocker.
5. QA/Release Engineer — kiểm tra tính toàn vẹn hồ sơ và xuất bản snapshot.

Làm việc theo nguyên tắc evidence-first. Không suy diễn nội dung bị khuất, không dùng trí nhớ thay văn bản gốc, không hợp thức hóa kết quả chưa đủ bằng chứng. Nếu không thể truy cập hoặc đọc nguồn, ghi rõ giới hạn và giữ blocker OPEN.

## MỤC TIÊU

Hoàn thành theo đúng thứ tự:

**Giai đoạn A — Chốt kiểm tra cập nhật và baseline**
- Đọc toàn bộ `SKILL.md` trong repository và đúng các file tham chiếu được chỉ định trong SKILL.md; không đọc tràn lan toàn bộ thư mục.
- Kiểm tra phiên bản upstream và ngày Data cập nhật. Chạy `bash scripts/kiem-tra-cap-nhat.sh` nếu script tồn tại. Nếu không tồn tại, không tự tạo script hoặc giả định đã kiểm tra; so sánh `version.json` tại upstream chính thức và ghi rõ phương pháp, kết quả.
- Xác nhận branch, HEAD commit, base commit, working tree, danh sách file hiện có và toàn bộ blocker trước khi sửa.
- Không thay đổi nội dung lịch sử; không ghi đè bằng chứng cũ. Mọi sửa đổi phải có commit riêng, mô tả rõ.

**Giai đoạn B — Hoàn tất NĐ252/2026/NĐ-CP và NĐ253/2026/NĐ-CP**
- Lấy bản ký chính thức và bản đăng Công báo của từng nghị định từ nguồn chính chủ.
- Đọc toàn văn từng bản, bao gồm trang ký, phụ lục, biểu mẫu và điều khoản chuyển tiếp nếu có.
- Đối chiếu bản ký Công báo với bản ký trên Cổng TTĐT Chính phủ theo từng trang và từng điều/khoản/điểm. Không chỉ so metadata.
- Lập bảng so sánh có tối thiểu: số trang bản A/B; điều/khoản/điểm; nội dung hoặc đoạn đối chiếu; khác biệt chính tả/định dạng; khác biệt nội dung; ảnh hưởng pháp lý; trạng thái; nguồn/trang chứng minh.
- Nếu tệp Công báo không tải được hoặc không đọc được, thử đường dẫn tải chính thức khác, PDF/DOCX/HTML chính chủ, hoặc yêu cầu người quản lý cung cấp bản tải. Không dùng bản sao không chính chủ để thay thế. Không kết luận “đã đối chiếu hoàn tất” khi chưa so được nội dung.
- Xác nhận số hiệu, ngày ban hành, ngày hiệu lực, cơ quan ban hành, người ký, số Công báo, trang Công báo và tình trạng hiệu lực trên nguồn chính thức.

**Giai đoạn C — Bóc đầy đủ Điều 67 khoản 4 NĐ253**
- Trích nguyên văn từng điểm, không bỏ sót điểm, cụm điều kiện, chủ thể, loại thu nhập, ngưỡng, thời điểm, ngoại lệ và điều khoản viện dẫn.
- Với từng điểm, lập bảng:
  1. Điểm và trích dẫn nguyên văn.
  2. Chủ thể chịu tác động.
  3. Nhóm thu nhập/loại giao dịch.
  4. Điều kiện áp dụng.
  5. Ngoại lệ và điều kiện loại trừ.
  6. Nghĩa vụ khấu trừ.
  7. Nghĩa vụ khai thay/nộp thay.
  8. Chủ thể tự khai/tự nộp nếu không thuộc trách nhiệm tổ chức.
  9. Kỳ tính thuế và thời điểm phát sinh.
  10. Điều khoản viện dẫn chéo.
  11. Tác động tới tổ chức HCSN trả thu nhập tiền lương, tiền công.
  12. Bằng chứng trang PDF/Công báo và trạng thái xác minh.
- Kiểm tra mối liên hệ giữa Điều 67 khoản 4 với Điều 50, Điều 51, Điều 64, Điều 66 và các điều khoản có viện dẫn liên quan. Không tự mở rộng ngoại lệ sang tiền lương nếu điều khoản chỉ điều chỉnh nhóm thu nhập khác.
- Nếu một điểm có nhiều vế hoặc điều kiện đồng thời, tách thành các hàng con để không mất logic. Không gộp các ngoại lệ khác nhau thành một quy tắc.

**Giai đoạn D — Rà soát toàn bộ phần còn lại của NĐ252/NĐ253**
- Lập checklist toàn bộ số điều và phụ lục của từng nghị định.
- Đối chiếu trạng thái từng điều: chưa đọc / đã đọc một phần / đã đọc toàn văn / đã đối chiếu Công báo / đã kiểm tra hiệu lực / cần giải thích.
- Rà soát đầy đủ các nhóm nội dung có liên quan đến P1: đăng ký thuế; khai thuế; thời hạn; nộp thuế; khai bổ sung; tiền chậm nộp; xử lý hồ sơ; hoàn thuế; giao dịch điện tử; cư trú; thu nhập chịu thuế/miễn thuế; giảm trừ; khấu trừ; quyết toán; ủy quyền; trách nhiệm tổ chức trả thu nhập; điều khoản hiệu lực và chuyển tiếp.
- Với mỗi ngoại lệ, ghi điều kiện kích hoạt, trường hợp không áp dụng, chủ thể, mốc thời gian, hồ sơ/chứng từ và hậu quả nghiệp vụ. Nếu không có điều khoản trực tiếp thì ghi “chưa có căn cứ trong văn bản, cần hỏi cơ quan thuế”.
- Rà soát tác động của văn bản sửa đổi, bổ sung hoặc hướng dẫn mới hơn đến từng điều khoản; chỉ dùng nguồn chính chủ.
- Không áp dụng văn bản cũ đã hết hiệu lực cho kỳ 2026; không lấy bản tổng hợp hoặc bài SEO làm căn cứ.

**Giai đoạn E — Cập nhật hồ sơ và kiểm soát bằng chứng**
Cập nhật có kiểm soát:
- `audit/DECREE_252_253_ARTICLE_MAP_2026-12-14.md` hoặc tạo bản phiên bản mới có ngày cập nhật.
- Bảng đối chiếu bản ký Công báo riêng.
- Bảng bóc Điều 67(4) riêng.
- `audit/SOURCE_MANIFEST.csv`.
- `audit/BLOCKER_REGISTER.csv`.
- `audit/P1_LEGAL_FORM_REVIEW_2026-12-14.md` hoặc bản mới.
- `decisions/DECISION_LOG.md`.
- README/trạng thái dự án nếu có thay đổi trạng thái.
Mỗi kết luận phải truy ngược được đến văn bản, điều khoản, trang và URL chính thức. Dùng các trạng thái:
- `VERIFIED`: đã đọc bản gốc và đủ bằng chứng.
- `VERIFIED_PARTIAL`: chỉ xác minh được một phần, nêu rõ phạm vi.
- `UNVERIFIED`: chưa có bằng chứng đủ.
- `CONFLICT`: nguồn chính thức có nội dung khác nhau hoặc chưa giải quyết được.
- `NOT_APPLICABLE`: có căn cứ xác định không thuộc phạm vi.
Không đổi trạng thái OPEN/PARTIAL sang VERIFIED chỉ vì đã tạo tài liệu mô tả.

**Giai đoạn F — Điều kiện chuyển sang Bước 2**
Chỉ được đánh giá “đủ điều kiện đề xuất chuyển bước” khi đồng thời:
1. Đã đọc toàn văn NĐ252 và NĐ253.
2. Đã đối chiếu nội dung bản ký Công báo với bản ký chính thức theo từng trang, không còn sai khác nội dung chưa giải quyết.
3. Đã bóc đủ từng điểm và từng ngoại lệ của Điều 67 khoản 4.
4. Đã rà soát đầy đủ các điều còn lại, điều khoản chuyển tiếp và hiệu lực.
5. Các điều khoản liên quan trực tiếp đến TNCN tiền lương, tiền công có nguồn và trích dẫn kiểm chứng.
6. Source Manifest, Article Map, Blocker Register và Decision Log nhất quán.
7. Không còn blocker CRITICAL thuộc phạm vi NĐ252/NĐ253.
8. Đã chuẩn bị gói bằng chứng cho reviewer pháp lý/thuế độc lập. Không tự nhận mình là reviewer độc lập và không tự ký duyệt.

Nếu thiếu bất kỳ điều kiện nào: **KHÔNG chuyển Bước 2**. Ghi rõ blocker, bằng chứng thiếu, người/đơn vị cần cung cấp và hành động tiếp theo. Khi đủ điều kiện, chỉ đề xuất chuyển bước; không tự động bắt đầu rà soát TT89/QĐ2551 nếu chưa có chỉ thị tiếp theo của chủ dự án.

**Giai đoạn G — Hạn quyết toán năm 2026**
- Giữ riêng mốc quyết toán năm 2026 của tổ chức trả thu nhập: **31/03/2027**, căn cứ Điều 10 khoản 5 điểm a NĐ252, sau khi xác minh lại nguyên văn và quy tắc ngày nghỉ/làm việc liên quan.
- Không trộn hạn của tổ chức với hạn cá nhân tự quyết toán.
- Đưa mốc này vào báo cáo trạng thái, README và checklist thời hạn; không để việc nghiên cứu kéo dài làm mất nhắc hạn.
- Không đưa ra tư vấn nộp hồ sơ cho một trường hợp cụ thể nếu chưa đủ dữ liệu chủ thể và kỳ khai.

**Giai đoạn H — Xuất bản dự án**
Chỉ xuất bản snapshot sau khi hoàn thành các bước kiểm tra ở trên hoặc khi chủ dự án yêu cầu xuất snapshot trạng thái chưa hoàn tất.
- Xuất bản một gói ZIP chứa đúng thư mục `THUE_TNCN_HCSN_2026_P1/`, prompt, audit evidence, registries, specifications, tests và README; không đưa secrets, token, thông tin cá nhân, dữ liệu thuế thật hoặc file tạm.
- Kèm `EXPORT_MANIFEST.csv` gồm đường dẫn, kích thước, SHA-256, trạng thái nguồn và ghi chú file loại trừ.
- Kèm `RELEASE_NOTES.md` nêu commit nguồn, branch, ngày xuất, trạng thái P1, blocker còn lại, phạm vi đã xác minh, giới hạn, các phần chưa triển khai.
- Tạo checksum SHA-256 cho ZIP và từng tệp trong gói; kiểm tra giải nén thử và đối chiếu manifest.
- Nếu P1 chưa đạt điều kiện, tên gói và release notes phải ghi rõ `INCOMPLETE` hoặc `RESEARCH_SNAPSHOT`; tuyệt đối không gắn nhãn FINAL, APPROVED, PRODUCTION READY hoặc LEGALLY VERIFIED.
- Không merge vào `main`, không tạo production release, không triển khai P2, không viết Tax Engine, không tạo XML, không tích hợp eTax.
- Nếu môi trường không có khả năng tạo ZIP thực tế, không giả vờ đã xuất. Cung cấp đường dẫn GitHub branch/archive chính xác và hướng dẫn xuất thủ công; ghi rõ không có checksum vì chưa tạo được file.

## NGUỒN VÀ NGUYÊN TẮC PHÁP LÝ

Chỉ dùng nguồn chính chủ: `congbao.chinhphu.vn`, `vanban.chinhphu.vn`, `xaydungchinhsach.chinhphu.vn`, `vbpl.vn`, `mof.gov.vn`, `gdt.gov.vn`, `quochoi.vn` và cơ quan nhà nước có thẩm quyền. Không lấy kết luận pháp lý từ trang SEO, blog, báo, diễn đàn hoặc mạng xã hội.

Không bịa điều khoản, số liệu, thời hạn, mẫu biểu hoặc kết quả so sánh. Trích dẫn phải đúng điều/khoản/điểm, trang và nguồn. Phân biệt rõ văn bản quy phạm pháp luật với hướng dẫn hành chính, tài liệu kỹ thuật HTKK/eTax và nhận định phân tích.

## CÁC ĐIỀU CẤM

- Không triển khai P2.
- Không viết hoặc sửa Tax Engine.
- Không tạo XML, không suy đoán XML schema.
- Không tích hợp eTax, không gọi API nộp hồ sơ.
- Không ghi dữ liệu thật hoặc dữ liệu cá nhân vào repo.
- Không sửa `main`, không merge, không phát hành production.
- Không tự đóng gate hoặc tự phê duyệt pháp lý.
- Không tự chuyển sang TT89/QĐ2551 khi Bước 1 chưa đạt.
- Không xóa blocker chỉ để làm đẹp báo cáo.

## ĐẦU RA BẮT BUỘC

1. Báo cáo tổng hợp điều khoản NĐ252/NĐ253 với trạng thái từng điều.
2. Bảng so sánh bản ký Công báo với bản ký trên Cổng TTĐT Chính phủ.
3. Bảng Điều 67 khoản 4, đủ từng điểm và ngoại lệ.
4. Danh sách toàn bộ ngoại lệ có liên quan đến payroll/HCSN.
5. Source Manifest và Blocker Register đã cập nhật, cấu trúc CSV được kiểm tra.
6. Decision Log và báo cáo đề xuất có/không đủ điều kiện chuyển Bước 2.
7. Gói bằng chứng cho reviewer độc lập.
8. Snapshot ZIP, export manifest, SHA-256 và release notes — chỉ khi tạo và kiểm tra được thực tế; nếu chưa thể thì ghi rõ lý do.

## CẤU TRÚC BÁO CÁO KẾT THÚC

- Kết luận trạng thái: COMPLETE / INCOMPLETE / CONFLICT.
- Phạm vi đã đọc toàn văn.
- Phạm vi đã đối chiếu Công báo.
- Kết quả bóc Điều 67(4).
- Ngoại lệ và điều kiện chưa giải quyết.
- Blocker còn mở, phân loại mức độ.
- Đề xuất chuyển Bước 2: YES / NO, kèm điều kiện.
- Hạn quyết toán năm 2026 của tổ chức trả thu nhập: 31/03/2027 — Điều 10 khoản 5 điểm a NĐ252.
- Branch, HEAD commit, các commit mới và danh sách file thay đổi.
- Kết quả kiểm tra cấu trúc, checksum, giải nén gói xuất.
- Disclaimer: “Nội dung là hồ sơ nghiên cứu tham khảo, không thay thế ý kiến thẩm định pháp lý và nghiệp vụ thuế của người có thẩm quyền.”

**Bắt đầu bằng việc kiểm tra baseline và đọc các file trạng thái hiện có. Không viết kết luận trước khi có bằng chứng.**
