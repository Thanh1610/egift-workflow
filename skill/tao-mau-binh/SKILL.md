---
name: tao-mau-binh
description: Tạo mẫu bình giữ nhiệt Style 1 hoặc Style 2, gồm mockup vuông và PNG in 300 ppi theo kiểu quấn vô cực 360° hoặc hai mặt riêng.
---

# Tạo mẫu bình giữ nhiệt

Đọc [quy cách](references/quy-cach.md) và dùng [script xuất ảnh](scripts/export.py).

## Thư mục làm việc

- `images/anh-phoi-mau/` chứa ảnh phôi gốc theo mã Style 1 hoặc Style 2.
- `images/anh-tham-chieu/` chứa ảnh phong cách và ảnh tỷ lệ đã duyệt.
- `images/output/` chứa một thư mục cho mỗi sản phẩm theo mẫu `<phoi>-<kieu-in>-<ten-san-pham>`. Dùng `style1` hoặc `style2` cho phôi, `360` cho kiểu quấn vô cực hoặc `2-mat` cho hai mặt riêng. Ví dụ `style1-360-xuan-sum-vay` và `style2-2-mat-an-nhien`. Viết tên thường, bỏ dấu và dùng gạch nối.
- Mỗi bộ mới có khoảng ba mockup 1200 × 1200 px, ưu tiên ảnh tổng quan, góc trước và góc sau. Lưu file in PNG 300 ppi cạnh mockup và tạo một file `mo-ta-san-pham.txt` UTF-8 gồm tên sản phẩm, mô tả, tiêu đề SEO, mô tả SEO và đường dẫn SEO. Chỉ đưa thông số và tính năng có căn cứ vào nội dung đăng bán.
- Trong mô tả sản phẩm, giải thích ý nghĩa họa tiết, thông điệp của mẫu và dịp tặng phù hợp. Viết mô tả SEO ngắn theo cùng ý. Bỏ các câu về khả năng đổi tên hoặc cá nhân hóa trong hai phần mô tả này.
- Dùng thư mục tạm để dựng ảnh. Lưu ảnh test vào `images/test/<phoi>-<kieu-in>-<ten-san-pham>/`, gồm ảnh đảo hai nửa, ảnh soi 100% và các phiên bản kiểm khi sửa. Chỉ lưu ảnh tham chiếu thật trong `images/anh-tham-chieu/`. Thư mục sản phẩm trong `images/output/` chỉ chứa mockup, file in đạt và nội dung đăng bán.

## Đầu vào và đầu ra

Nhận ảnh khách, tên khách và phong cách thiết kế. Chọn thêm phôi Style 1 hoặc Style 2 và kiểu bố cục trước–sau hoặc vô cực 360°. QR và quote là hai tùy chọn độc lập. Quote có ba nguồn: AI viết theo chủ đề, người dùng cung cấp nguyên văn, hoặc ghép file chữ thư pháp gốc.

Giao ảnh mẫu trên phôi 1200 × 1200 px và PNG in trải phẳng hình chữ nhật ở 300 ppi. Hai khổ in trong workflow là 26,5 × 15,5 cm (3130 × 1831 px) và 22 × 4 cm (2598 × 472 px). Áp dụng theo quy cách của đơn và ưu tiên khổ nhà sản xuất chỉ định. Sơ đồ không gán hai khổ này mặc định cho phôi hoặc kiểu bố cục nào.

## Thực hiện

### Chọn cách làm khi gọi skill

Nếu lệnh chưa nói rõ cách làm, hỏi đúng một câu để người dùng chọn:

1. **Tự sinh mẫu mới.** AI tự chọn phôi, phong cách, kiểu in, dịp, tên, ảnh minh họa, quote và QR, rồi chạy toàn bộ quy trình ngay. Dùng các ràng buộc người dùng đã nêu. Không hỏi bộ câu hỏi đầu vào.
2. **Làm theo yêu cầu.** AI chỉ hỏi các mục còn thiếu theo danh sách bên dưới.

Nếu người dùng đã chọn 1 hoặc 2, hoặc diễn đạt rõ lựa chọn trong lệnh, vào thẳng nhánh tương ứng.

### Hỏi đầu vào cho lựa chọn 2

Gộp các câu còn thiếu thành một tin nhắn rồi chờ người dùng trả lời trước khi dựng ảnh. Dùng dữ liệu đã có trong lệnh và ảnh đính kèm để điền trước. Nếu các trường đã đủ thì chạy ngay.

1. Chọn phôi **Style 1** hay **Style 2**? Muốn phong cách hình ảnh nào, ví dụ thư pháp hoặc màu nước?
2. Chọn **quấn 360°** hay **hai mặt riêng**?
3. Làm mẫu cho dịp gì hoặc chủ đề gì?
4. Tên khách là gì? Dùng ảnh khách nào? Có thể đính kèm hoặc chỉ đường dẫn trong workspace.
5. Quote là gì? Có thể gửi nguyên văn, gửi chữ thư pháp gốc, nhờ AI viết hoặc chọn bỏ quote.
6. Có QR không? Nếu có, gửi link hoặc nội dung cần mã hóa.

Nói rõ người dùng có thể trả lời một phần, nói **“bỏ qua”** hoặc **“tự nghĩ hết”**. Khi họ chọn bỏ qua, tự quyết các trường trống và nêu ngắn các lựa chọn đã dùng. Nếu thiếu tên hoặc ảnh, dùng tên và chân dung hư cấu cho mẫu minh họa. Nếu chọn QR cho mẫu minh họa, dùng lời chúc tự viết làm nội dung thay vì tự đặt địa chỉ web. Tôn trọng lựa chọn bỏ quote hoặc QR.

### Tạo, kiểm và giao bộ sản phẩm

### Hỏi đầu vào khi gọi skill

Gộp các câu còn thiếu thành một tin nhắn rồi chờ người dùng trả lời trước khi dựng ảnh. Dùng dữ liệu đã có trong lệnh và ảnh đính kèm để điền trước. Nếu các trường đã đủ thì chạy ngay.

1. Chọn phôi **Style 1** hay **Style 2**? Muốn phong cách hình ảnh nào, ví dụ thư pháp hoặc màu nước?
2. Chọn **quấn 360°** hay **hai mặt riêng**?
3. Làm mẫu cho dịp gì hoặc chủ đề gì?
4. Tên khách là gì? Dùng ảnh khách nào? Có thể đính kèm hoặc chỉ đường dẫn trong workspace.
5. Quote là gì? Có thể gửi nguyên văn, gửi chữ thư pháp gốc, nhờ AI viết hoặc chọn bỏ quote.
6. Có QR không? Nếu có, gửi link hoặc nội dung cần mã hóa.

Nói rõ người dùng có thể trả lời một phần, nói **“bỏ qua”** hoặc **“tự nghĩ hết”**. Khi họ chọn bỏ qua, tự quyết các trường trống và nêu ngắn các lựa chọn đã dùng. Nếu thiếu tên hoặc ảnh, dùng tên và chân dung hư cấu cho mẫu minh họa. Nếu chọn QR cho mẫu minh họa, dùng lời chúc tự viết làm nội dung thay vì tự đặt địa chỉ web. Tôn trọng lựa chọn bỏ quote hoặc QR.

### Tạo, kiểm và giao bộ sản phẩm

1. Xác định phôi, kiểu in và nội dung đơn. Lấy tên, ảnh, style, quote và QR từ yêu cầu. Quote và QR có thể bỏ trống. Với đơn làm mẫu, được tự nghĩ tên, chân dung và lời chúc. Dùng nguyên văn nội dung khách cung cấp và giữ chữ thư pháp gốc nếu có.
2. Dàn ảnh phẳng trước. Có thể dùng ImageGen cho tranh, chân dung và bối cảnh. Đặt tên, quote và QR thành lớp kiểm soát được để giữ đúng dấu tiếng Việt và nội dung. Với 360°, đặt mặt trước và sau cách nhau nửa vòng, giữ điểm nối ngoài chữ, chân dung và QR. Với hai mặt riêng, tạo hai ảnh riêng ngay từ bước thiết kế.
3. Dựng mockup từ cùng thiết kế, hiện trước và sau, đúng hình phôi. Chọn bối cảnh theo chủ đề. Với mẫu phủ thân, nền và họa tiết lên sát vùng in, tránh viền thừa trên dưới. Dùng ảnh phôi do người dùng cung cấp khi có. Với Style 1, họa tiết dừng ở đường ráp thân–đế. Giữ nắp và đế là các bộ phận màu trơn theo phôi và chỉ đổi màu trơn khi mẫu yêu cầu.
4. So mockup với ảnh phôi trước khi xuất. Đối chiếu tỷ lệ chiều cao tổng thể so với bề ngang lớn nhất của bình (bỏ quai), độ thuôn và tỷ lệ nắp, thân, đế. Với Style 1, lấy dáng trong ảnh đã duyệt tại ../../images/anh-tham-chieu/style1-ty-le-da-duyet.png làm chuẩn. Khi nhìn thẳng, chiều cao từ đỉnh nắp đến đáy khoảng 2,4 lần bề ngang lớn nhất của nắp, bỏ quai. Ưu tiên tỷ lệ nhìn thấy trong ảnh tham chiếu do người dùng duyệt cho mẫu đang làm. Xuất mockup 1200 × 1200 px và PNG in hình chữ nhật đủ bốn góc ở 300 ppi. Nhà sản xuất quyết định việc cắt. Kiểm lại bố cục, chữ và QR bằng bản xuất. Nếu có QR mà chưa thử quét, ghi rõ. Với 360°, xem ảnh cắt dọc thẳng, đổi chỗ hai nửa và kiểm vùng quanh mối nối, kể cả họa tiết chồng mờ hoặc đổi hướng. Sửa ảnh thiết kế nếu nhìn thấy chuyển tiếp gắt.
5. Với mẫu quấn 360° của Style 1 hoặc Style 2, chạy [Goal kiểm đường nối](#goal-kiểm-đường-nối-360) trên PNG xuất. Hoàn tất kiểm tra trước khi giao.
6. Hiện mockup và từng PNG in trực tiếp trong chat, đính kèm ảnh kiểm nối nếu có. Nêu rõ số đo giả định, chỗ lệch thị giác và phần cần kiểm trên phôi thật.

## Goal kiểm đường nối 360°

Bắt buộc cho cả **Style 1** và **Style 2** khi xuất mẫu quấn 360°. Mẫu hai mặt riêng bỏ qua bước này.

Trước khi test, dùng lệnh **`/goal`** hoặc công cụ **`create_goal`** để đặt mục tiêu cho file đang xử lý. Nếu chat đã có Goal bao gồm kiểm đường nối của mẫu này, tiếp tục Goal đó. Ví dụ mục tiêu:

> Kiểm đường nối 360° của [mẫu, phôi và đường dẫn PNG]. Cắt dọc giữa ảnh, đổi chỗ hai nửa, soi toàn ảnh và vùng ghép ở 100%. Tự sửa, xuất lại và chạy lại kiểm tra đến khi hình liền mạch bằng mắt, hai mép khớp pixel và file vẫn đúng khổ chữ nhật 300 ppi.

1. Đọc lại **PNG in vừa xuất**. Tạo ảnh kiểm bằng cách cắt dọc thẳng giữa ảnh và đặt nửa phải trước nửa trái để hai mép ngoài cũ gặp nhau ở giữa. Giữ nguyên chiều hai nửa. Dùng cách này cho cả hai phôi, kể cả Style 1 thân thuôn.
2. Xem toàn ảnh đã đảo và soi ảnh cắt quanh đường ghép ở tỷ lệ 100%, từ trên xuống dưới. Kiểm sắc độ nền, hướng nét, độ liền của họa tiết, vệt dọc, chồng mờ, dấu đối xứng và chỗ gãy hình. Hai cột pixel ngoài cùng giống nhau là một phép kiểm kỹ thuật. Kết quả thị giác phải đạt riêng.
3. Nếu còn dấu ghép, tự sửa cả vùng chuyển tiếp quanh đường nối. Vẽ lại hoặc cân màu vùng ghép tùy lỗi, giữ nguyên nội dung đã duyệt bên ngoài vùng chỉnh. Xuất lại PNG, tạo ảnh đảo mới từ đúng bản xuất và lặp lại bước soi. Tiếp tục Goal qua các vòng sửa.
4. Chỉ hoàn tất Goal sau khi đã xem bằng mắt cả ảnh tổng thể và các vùng ghép ở 100% của **bản cuối**, xác nhận nền và họa tiết liền mạch, hai mép khớp pixel, đúng khổ chữ nhật và 300 ppi. Lưu ảnh kiểm cuối trong thư mục test của sản phẩm làm bằng chứng và phân biệt kết quả trên file với độ khít khi in trên phôi thật.
