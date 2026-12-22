# Trả lời bài N3

## 1. Position và điểm tựa

| Phần tử | Position | Điểm tựa hoặc khung nhìn |
| --- | --- | --- |
| Nút `.call-button` | `fixed` | Khung nhìn (viewport), cách mép phải và mép dưới 1rem. |
| Phần đầu trang `header` | `sticky` | Mép trên của vùng cuộn trang (khung nhìn), với `top: 0`. |
| Nhãn `.new-tag` | `absolute` | Thẻ món `.menu-item` chứa nhãn vì thẻ có `position: relative`. Nhãn cách mép trong của viền trên và viền phải 0.75rem, không có lề. |

Thẻ món có `position: relative` nhưng không đặt tọa độ dịch chuyển nên vẫn nằm ở vị trí ban đầu.

## 2. Vì sao nút cần z-index?

`position: fixed` giữ nút ở một vị trí cố định so với khung nhìn, nhưng không tự bảo đảm nút nằm trên mọi phần tử khác.

Nếu bỏ `z-index` của nút, giá trị trở về `auto`. Nút và các thẻ món được định vị cùng mức xếp lớp mặc định. Nút đứng trước `main` trong HTML, còn các thẻ món có `position: relative` đứng sau nên có thể được vẽ đè lên nút khi chồng nhau.

Đặt `z-index: 30` cho nút và `z-index: 20` cho header giúp cả hai nằm trên các thẻ món. Các giá trị đều nhỏ hơn 100.

## 3. Tránh che chữ

- Chừa `padding-right: 5rem` cho tiêu đề h3 để tên món không chồng lên nhãn.
- Đặt `padding-bottom` của footer thành `5rem` (80px khi cỡ chữ mặc định là 16px) để có khoảng trống cho nút khi cuộn đến cuối trang.

## 4. Tự kiểm

Script `python kiem_tra.py`: 33/33 mục đạt.

Cần đối chiếu trực tiếp trong trình duyệt ở chiều rộng 390px:

- Cuộn 300px, 600px và cuối trang: nút cách phải và dưới khung nhìn 16px, kiểm tra phần tử tại giữa nút là `.call-button`.
- Cuộn cuối trang: dòng địa chỉ nằm hoàn toàn phía trên nút.
- Nhãn có `top` và `right` tính toán bằng 12px; kiểm tra tên món không bị che.
- Kiểm tra không cuộn ngang ở 390px và 1280px.

Chưa xác nhận các phép đo bằng trình duyệt hoặc trình kiểm W3C.
