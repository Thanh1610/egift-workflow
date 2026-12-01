# Quy cách theo phôi và kiểu in

| Phôi | Dáng mockup | Thông số quấn mặc định của mẫu thử |
| --- | --- | --- |
| Style 1 | Thân thuôn, nắp gài trắng, quai vải | Khổ chữ nhật thử khoảng 219,91 × 155 mm, tính theo đường kính trên 70 mm. |
| Style 2 | Thân trụ 20 oz, nắp trượt trong, không quai | Đường kính 73,7 mm, chiều cao vùng in 155 mm. Xuất hình chữ nhật rộng khoảng 231,54 mm. |

Thông số mặc định là số đo thử. Ưu tiên khổ chữ nhật nhà sản xuất chốt cho đơn. File giao là PNG chữ nhật đủ bốn góc. Nhà sản xuất quyết định việc bù thuôn, chừa mí và cắt.

Kiểu hai mặt nhận hai vùng in độc lập. Truyền chiều ngang và cao cho từng mặt. Ví dụ thử trước đây dùng 265 × 155 mm cho mặt trước và 220 × 40 mm cho mặt sau. Chỉ dùng cặp này khi áp dụng cho đơn đang làm.

## Chạy script

Cần Python và Pillow. Có thể dùng Python trong runtime đóng gói của Codex nếu đã cài đủ thư viện. Chuẩn bị artwork theo tỷ lệ của vùng in và mockup vuông trước khi xuất. Script crop giữa với sai khác tỷ lệ cho phép tối đa 2%.

```text
python scripts/export.py --style 1 --mode wrap --art panorama.png --mockup mockup.png --out output/style1
python scripts/export.py --style 2 --mode wrap --art panorama.png --mockup mockup.png --out output/style2
python scripts/export.py --style 2 --mode faces --front front.png --front-mm 265 155 --back back.png --back-mm 220 40 --mockup mockup.png --out output/hai-mat
```

Đặt `--height-mm` và `--top-mm` khi thay số đo quấn. Có thể đặt trực tiếp chiều ngang file bằng `--width-mm`. Ảnh kiểm nối là hình chữ nhật cắt dọc thẳng và đổi chỗ hai nửa.
