# Hồ sơ Chrome Web Store

Tên hiển thị là **eGift · Tạo mẫu bình**. Chọn **Unlisted** trong mục Distribution.

## Mô tả Store

Tạo mockup và file in bình giữ nhiệt theo Style 1 hoặc Style 2. Gửi yêu cầu từ thanh bên Chrome, theo dõi từng bộ trong hàng đợi, xem ảnh và sao chép mô tả sản phẩm kèm SEO. Hỗ trợ mẫu quấn 360° và in hai mặt riêng.

Cần eGift Runner trên Windows, Python và Codex CLI đã đăng nhập ChatGPT. File đầu ra được lưu trong workspace trên máy.

## Quyền và dữ liệu

- `sidePanel` để cung cấp giao diện tạo mẫu và hàng đợi.
- `storage` để giữ mã kết nối runner trên Chrome.
- `clipboardWrite` để sao chép mô tả hoặc yêu cầu do người dùng chủ động chọn.
- `http://127.0.0.1/*` để kết nối đến runner trên máy. Extension gửi yêu cầu đến cổng 8765.
- Khai báo dữ liệu người dùng phù hợp với tên, ảnh khách, lời chúc và nội dung QR có thể được nhập trong form. Tham chiếu [chính sách quyền riêng tư](PRIVACY.md) và công khai văn bản này tại URL dùng trong dashboard.

## Tệp nộp và hướng dẫn duyệt

Nộp ZIP Chrome có `manifest.json` ở gốc cùng ảnh 1280 × 800 và icon 128 px. Gói Windows tải riêng từ kênh phát hành. Ghi rõ trong hướng dẫn kiểm thử cách cài runner, yêu cầu đăng nhập Codex CLI và cách dùng mã kết nối sinh ra trên từng máy. Cố định các URL tải xuống và quyền riêng tư trước khi gửi xét duyệt.
