## N3. Nút "Gọi đặt bàn" cố định của quán lẩu

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `fixed`, `sticky`, cặp `relative` – `absolute`, `z-index` và thứ tự viết trong mã (Lesson 03); vùng đệm (Lesson 02)

**Bối cảnh.** Quán lẩu Khói Chiều muốn khách xem thực đơn trên điện thoại bấm được ngay nút "Gọi đặt bàn" ở góc màn hình, thanh điều hướng luôn ở đầu, nhãn "Món mới" gọn ở góc thẻ. Bản bạn Tín làm thử: nút có lúc bị thẻ món đè, cuộn hết trang thì nút che dòng địa chỉ.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N3, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu N3, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa `css/style.css` (không sửa HTML) để:

- Phần đầu trang dính ở mép trên khi cuộn, nằm trên các thẻ món.
- Nhãn `.new-tag` ở góc trên bên phải thẻ món, cách viền trên và viền phải 0.75rem, không lề; thẻ món không dời.
- Nút `.call-button` cách mép phải và mép dưới khung nhìn 1rem dù cuộn tới đâu, luôn nằm trên thẻ món (nút đứng trước `main` trong mã).
- Chân trang có đệm dưới 5rem để khi cuộn hết trang nút không che chữ.
- Ở 390 px, nhãn "Món mới" không đè lên chữ của tên món.
- Mọi `z-index` là số nhỏ, không quá 100.

Tệp phát: `N3.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** `css/style.css` và `tra_loi.md`: với nút, phần đầu trang, nhãn, ghi `position` và điểm tựa (hoặc khung nhìn); giải thích vì sao bỏ `z-index` của nút thì nút bị thẻ món đè dù là `fixed`. Kiểm ở 390 px:

| Kiểm | Kết quả mong đợi |
|---|---|
| Cuộn 300 px, 600 px, cuộn hết trang | Nút cách mép phải và mép dưới khung nhìn 16 px; chuột phải vào giữa nút, chọn Kiểm tra: phần tử là nút |
| Cuộn hết trang | Dòng địa chỉ ở chân trang nằm trọn phía trên nút |
| Nhãn "Món mới" | Cách viền trên và viền phải thẻ 12 px; không đè lên chữ của tên món |

**Tự kiểm.** Trong thư mục `N3`, chạy `python kiem_tra.py`.
