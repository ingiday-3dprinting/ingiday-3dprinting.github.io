# In Gì Đây - 3D Printing

Trang web đi kèm các sản phẩm in 3D có gắn chip NFC của shop **In Gì Đây - 3D Printing**.
Khách chạm điện thoại vào sản phẩm là mở được trang tương ứng, không cần cài ứng dụng.

- Shopee / TikTok Shop: **In Gì Đây - 3D Printing**
- Fanpage: [facebook.com/ingiday](https://facebook.com/ingiday)

---

## Sản phẩm

### Tag NFC

| Bộ sưu tập | Mô tả | Trang |
|---|---|---|
| **Dê Tân Mùi 2026** | Bộ 8 móc khóa Dê Tết, mỗi con một lời chúc bằng video | [Xem bộ sưu tập](https://ingiday-3dprinting.github.io/tag-nfc/de-tan-mui-2026/) |
| **Thú cưng** | Thẻ vòng cổ / móc khóa NFC lưu hồ sơ thú cưng (tên, chủ, số điện thoại, ghi chú) | [Tạo hồ sơ](https://ingiday-3dprinting.github.io/tag-nfc/thu-cung/) |

---

## Cách dùng

**Dê Tân Mùi 2026**
Chạm mặt sau móc khóa vào phần đầu điện thoại (iPhone) hoặc giữa lưng máy (Android) để xem video chúc Tết của từng con dê.

**Thú cưng**
1. Mở trang **Tạo hồ sơ**, điền thông tin thú cưng và liên hệ của chủ.
2. Bấm **Chép link**.
3. Mở ứng dụng NFC Tools → **Ghi** → **Thêm bản ghi** → **URL / URI**, dán link rồi chạm tag để ghi.

Ai nhặt được thú cưng chỉ cần chạm điện thoại vào thẻ là thấy thông tin liên hệ.

---

## Quyền riêng tư

Thông tin chữ của hồ sơ (tên bé, tên chủ, số điện thoại, lời nhắn) **không được lưu trên máy chủ nào**. Toàn bộ nằm trong chính đường link ghi vào tag, trang web chỉ đọc và hiển thị. Muốn đổi thông tin, chủ nuôi tạo link mới và ghi đè lên tag.

Riêng **ảnh thật của bé** (chỉ khi chủ nuôi chọn tải ảnh lên) được lưu trên dịch vụ ảnh [ImgBB](https://imgbb.com), và **ai có link đều xem được ảnh đó**. Tính năng này không bắt buộc, có thể dùng hình có sẵn thay thế.

---

## Cấu trúc thư mục

```
tag-nfc/
├── de-tan-mui-2026/     Bộ 8 Dê Tết: trang tổng + 8 trang video (1 → 8)
└── thu-cung/            Trang tạo và xem hồ sơ thú cưng
p/                       Đường dẫn ngắn cho link hồ sơ thú cưng (tự chuyển sang tag-nfc/thu-cung/)
```

---

© 2026 In Gì Đây - 3D Printing. Thiết kế, video và nội dung thuộc về shop.
