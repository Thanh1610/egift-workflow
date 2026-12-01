# Quyền riêng tư của eGift Studio

eGift Studio giúp bạn tạo mockup, file in và mô tả sản phẩm bằng Codex CLI. Thanh bên không đọc nội dung các trang web đang mở.

Khi bạn nhập tên, lời chúc, nội dung QR hoặc chọn ảnh khách, thanh bên gửi dữ liệu đó đến eGift Runner tại `127.0.0.1` trên máy bạn. Runner lưu yêu cầu, ảnh đã chọn và nhật ký trong `.egift-local/`. Kết quả được lưu trong workspace. Chrome lưu mã kết nối cục bộ để bạn có thể mở lại thanh bên.

Khi bạn yêu cầu tạo sản phẩm, runner gọi Codex CLI. Nội dung cần thiết cho yêu cầu có thể được Codex chuyển đến OpenAI hoặc công cụ tạo ảnh được bật trong phiên Codex để xử lý. Việc xử lý đó tuân theo các điều khoản và cài đặt dữ liệu của tài khoản Codex bạn đang sử dụng. Thanh bên không truy cập thông tin đăng nhập Codex. eGift Studio không có máy chủ thu thập dữ liệu riêng, quảng cáo hay đo lường sử dụng trong extension.

Ảnh khách, hàng đợi và nhật ký nằm trên máy cho đến khi bạn xóa chúng. Bạn có thể dừng runner rồi xóa dữ liệu hàng đợi và ảnh tải trong `.egift-local/`, và xóa các bộ đã tạo trong `images/output/` nếu không còn cần. Có thể xóa mã kết nối đã lưu bằng cách gỡ extension khỏi Chrome.

Liên hệ hoặc báo vấn đề qua [repo eGift Workflow](https://github.com/Thanh1610/egift-workflow/issues).
