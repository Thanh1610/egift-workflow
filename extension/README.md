# eGift Studio cho Chrome

Extension chạy cùng runner trên máy Windows. Runner gọi Codex CLI bằng phiên đăng nhập ChatGPT đã lưu và dùng skill `tao-mau-binh` trong workspace.

## Cài từ bản phát hành

1. Cài extension từ link Chrome Web Store của eGift Studio khi link đã được phát hành.
2. Cài Python 3.11 trở lên và Codex CLI, rồi đăng nhập CLI bằng tài khoản ChatGPT với `codex login`.
3. Giải nén gói Windows và chạy `Install.cmd`. Bộ cài tạo thư mục eGift Studio cho tài khoản Windows hiện tại, cài thư viện xử lý ảnh vào môi trường riêng và tạo lối tắt trong Start Menu.
4. Mở **eGift Studio** từ Start Menu để chạy runner. Trong thanh bên Chrome, chọn **Kết nối**, nhập mã `Connection code` hiện trên terminal và lưu.

## Thử từ mã nguồn

1. Từ gốc workspace, kiểm tra bằng `codex login status`. Nếu chưa đăng nhập, chạy `codex login` và chọn đăng nhập bằng ChatGPT.
2. Chạy `python extension/runner.py` trong PowerShell. Giữ runner chạy trong lúc xử lý hàng đợi. Dòng `Connection code` là mã kết nối cục bộ.
3. Mở `chrome://extensions`, bật **Developer mode**, chọn **Load unpacked** rồi chọn thư mục `extension/chrome`.
4. Bấm biểu tượng **eGift · Tạo mẫu bình** trên Chrome. Trong thanh bên, chọn **Kết nối**, nhập mã và lưu.

Runner dùng sandbox `workspace-write` ở chế độ Windows `unelevated`. Để dùng thiết lập sandbox Windows mặc định của máy, chạy `python extension/runner.py --default-windows-sandbox`. Runner chỉ nghe trên `127.0.0.1:8765`.

## Tạo và theo dõi

- **Tự sinh mẫu** nhận phôi, kiểu in, số bộ, số QR và chủ đề tùy chọn.
- **Theo yêu cầu** nhận thêm phong cách, tên, ảnh, lời chúc và nội dung QR. Có thể chọn ảnh từ máy hoặc nhập đường dẫn ảnh tương đối trong workspace.
- Runner xử lý từng bộ theo thứ tự và lưu hàng đợi trong SQLite. Đóng sidebar vẫn giữ công việc đang chạy nếu runner còn mở. Khi khởi động lại runner, bộ dang dở hiện **Bị gián đoạn**. Bấm **Chạy lại** để giao lại cùng mã và thư mục tạm cho Codex.
- Nếu CLI không chạy được, dùng **Sao chép lệnh** để làm bộ đó trong Codex desktop. Bộ làm thủ công lưu trong thư mục output của workspace.
- Khi hoàn tất, thanh bên có ảnh xem trước, hai khổ in, nút sao chép SEO và nút mở thư mục sản phẩm. Runner kiểm tên file, kích thước và mật độ in trước khi ghi nhận hoàn tất. Codex thực hiện kiểm QR và kiểm đường nối theo skill.

Ảnh hoàn chỉnh nằm ở `images/output/style1/` hoặc `images/output/style2/`. Nhật ký, mã kết nối, hàng đợi và ảnh tải lên nằm trong `.egift-local/` và được Git bỏ qua. Giới hạn sử dụng của tài khoản Codex vẫn áp dụng.
