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
| **Thiệp Tết NFC** | Móc khóa Dê Tết (8 mẫu): người tặng tự thiết kế thiệp chúc Tết — chọn dê, nền, biểu tượng, lời chúc, vòng quay lì xì | [Tạo thiệp](https://ingiday.id.vn/de/) |
| **Thú cưng** | Thẻ vòng cổ / móc khóa NFC lưu hồ sơ thú cưng (tên, chủ, số điện thoại, ghi chú) | [Tạo hồ sơ](https://ingiday.id.vn/thucung/) |
| **Clicky thể thao** | Móc khóa clicky NFC 6 môn. Trang cá nhân (rủ ra sân, nhật ký, huy hiệu) hoặc trang nhóm (điểm danh, lịch, quỹ, xếp hạng, album) | [Tạo trang](https://ingiday.id.vn/thethao/) |

---

## Cách dùng

**Thiệp Tết NFC**
Mỗi móc khóa dê được shop ghi sẵn một thiệp mặc định. Chạm mặt sau móc khóa vào phần đầu điện thoại (iPhone) hoặc giữa lưng máy (Android) để mở thiệp.

Muốn tự thiết kế thiệp cho người thân:
1. Mở trang **Tạo thiệp** (hoặc bấm "Tạo thiệp cho người thân" ở cuối thiệp).
2. Chọn con dê, phông nền, tối đa 4 biểu tượng Tết (kéo thả trên thiệp), sửa lời chúc, ghi tên người tặng, chọn kiểu chữ.
3. Bật **vòng quay lì xì** nếu muốn: tối đa 8 ô (1k → 10tr, Thêm lượt, Chúc may mắn lần sau, Một cái ôm). Người nhận quay thoải mái, trúng ô nào thì chụp màn hình gửi người tặng.
4. Bấm **Chép link**, mở NFC Tools → **Ghi** → **Thêm bản ghi** → **URL / URI**, dán link rồi chạm móc khóa để ghi. **Không** chọn "Khóa" tag.

Link thiệp thường dưới 136 ký tự (vừa tag NTAG213). Lời chúc rất dài cần tag NTAG215 (tối đa ~490 ký tự); trang tự báo khi vượt.

**Thú cưng**
1. Mở trang **Tạo hồ sơ**, điền thông tin thú cưng và liên hệ của chủ.
2. Bấm **Chép link**.
3. Mở ứng dụng NFC Tools → **Ghi** → **Thêm bản ghi** → **URL / URI**, dán link rồi chạm tag để ghi.

Ai nhặt được thú cưng chỉ cần chạm điện thoại vào thẻ là thấy thông tin liên hệ.

**Clicky thể thao**
1. Mở trang **Tạo trang**, chọn "Của riêng mình" hoặc "Của cả nhóm", điền tên và đặt mật khẩu.
2. Lưu lại **mã khôi phục** hiện ra sau khi tạo, dùng khi quên mật khẩu.
3. Chép link rồi ghi vào móc theo hướng dẫn ngay trên trang. Link dùng mãi, sửa thông tin không cần ghi lại móc.
4. Trang nhóm: vào Nhóm → Mời thành viên để gửi link mời. Người chưa được mời chạm móc chỉ thấy tên nhóm và số liên lạc.

---

## Quyền riêng tư

Thông tin chữ của hồ sơ thú cưng (tên bé, tên chủ, số điện thoại, lời nhắn) và của thiệp Tết (lời chúc, tên người tặng, vòng quay) **không được lưu trên máy chủ nào**. Toàn bộ nằm trong chính đường link ghi vào tag, trang web chỉ đọc và hiển thị. Muốn đổi thông tin, tạo link mới và ghi đè lên tag.

**Clicky thể thao thì khác:** thông tin trang cá nhân và trang nhóm (tên, số điện thoại, lịch, điểm danh, thu chi quỹ, nhật ký) **được lưu trên máy chủ của shop** (Cloudflare) để nhiều người cùng dùng và sửa được. Trang cá nhân thì ai chạm móc hoặc có link đều xem được, riêng tên sân trong nhật ký chỉ chủ trang thấy. Trang nhóm thì người ngoài chỉ thấy tên nhóm, giới thiệu và số liên lạc. Số tài khoản quỹ chỉ người trong nhóm thấy, mã QR được vẽ ngay trên điện thoại. Mật khẩu chỉ lưu dạng đã băm. Chủ trang bấm "Xóa hẳn trang này" là dữ liệu bị xóa. Ảnh lưu ở ImgBB: xóa trong album là ảnh biến mất khỏi trang, nhưng file trên ImgBB vẫn còn với ai đã giữ link ảnh.

Dữ liệu thời tiết: [MET Norway](https://www.met.no/en), giấy phép CC BY 4.0.

Riêng **ảnh thật của bé** (chỉ khi chủ nuôi chọn tải ảnh lên) được lưu trên dịch vụ ảnh [ImgBB](https://imgbb.com), và **ai có link đều xem được ảnh đó**. Tính năng này không bắt buộc, có thể dùng hình có sẵn thay thế.

---

## Cấu trúc thư mục

```
index.html, m/           Trang chủ: bàn in 3D các dòng móc NFC và cách dán link
de/                      Thiệp Tết NFC: trình tạo thiệp + trang xem thiệp (anh/: hình 8 con dê)
thucung/                 Trang tạo và xem hồ sơ thú cưng
thethao/                 Clicky thể thao: tạo, xem, sửa trang cá nhân và trang nhóm
tag-nfc/                 Địa chỉ cũ, tự chuyển sang 3 trang ở trên
t/                       Đường dẫn ngắn cho link móc thể thao (tự chuyển sang thethao/)
p/                       Đường dẫn ngắn cho link hồ sơ thú cưng (tự chuyển sang thucung/)
l/                       Đường dẫn ngắn cho link thiệp Tết (tự chuyển sang de/)
```

---

© 2026 In Gì Đây - 3D Printing. Thiết kế và nội dung thuộc về shop.

## Bảo mật: đọc trước khi sửa trang

Ba trang `/de/`, `/thucung/`, `/thethao/` chỉ chạy đúng các đoạn script có sẵn trong trang (thẻ `Content-Security-Policy`). Sửa script dù một chữ thì phải tính lại, nếu không trang sẽ trắng:

    python3 cong-cu/csp.py .

Chữ do khách nhập luôn phải bọc `E(...)` hoặc `esc(...)` trước khi đưa vào `innerHTML`.
