# Google Sites publishing guide

The current Google Sites developer page states that the Sites API is deprecated and only accesses Classic Sites; it cannot access the rebuilt New Google Sites. This repo therefore cannot create or edit a New Google Site through GitHub Actions.

## Site map
- Trang chủ: THUẾ TNCN HCSN 2026.
- Tổng quan hệ thống: giới thiệu 7 phân hệ và giới hạn MVP.
- Hướng dẫn sử dụng: dữ liệu demo và thao tác.
- Phạm vi pháp lý: Legal Gate đang mở; không có kết luận phê duyệt thuế.
- Bảo mật: không nhập dữ liệu cá nhân thật.
- Truy cập Web App: nhúng/liên kết URL sau khi chủ tài khoản triển khai.

## Publish
1. Open Google Sites in the authorized Workspace account and create a blank site.
2. Add pages from the site map.
3. Use Insert → Embed → URL and paste the Apps Script Web App URL; if frame policy prevents embedding, use a link button.
4. Restrict site sharing for the first review.
5. Verify site sharing and Web App access settings before publication.

No Google Site has been created or published by this commit. No Web App deployment URL exists until the owner authenticates and deploys the script.
