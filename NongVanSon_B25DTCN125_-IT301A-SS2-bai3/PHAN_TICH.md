# Phân tích và thiết kế: Vietjet Check-in CLI

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1.1 Xem toàn bộ | Lựa chọn 1 | In từng hành khách theo thứ tự và `Tổng: <n> hành khách` | Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 1.2 Xem k người đầu | Chọn 2, nhập k nguyên dương | In tối đa k người đầu; k lớn hơn n thì in tất cả | k không phải số nguyên dương: `Lỗi: Số hành khách phải là số nguyên dương`; danh sách không đổi |
| 1.3 Xem k người cuối | Chọn 3, nhập k nguyên dương | In tối đa k người cuối, giữ thứ tự ban đầu | k không hợp lệ: cùng thông báo trên; danh sách không đổi |
| 2. Check-in | Mã, họ tên, kg hành lý | Chèn theo mã tăng dần; in `Đã check-in <mã> ở vị trí <i>/<n>.` | Mã sai định dạng: `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`; mã trùng: `Lỗi: Mã đặt chỗ <MÃ> đã check-in`; tên trống: `Lỗi: Họ tên không được để trống`; kg sai: `Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg`. Danh sách giữ nguyên |
| 3.1 Tìm tuần tự | Chọn 1, mã | In hành khách hoặc `không có <mã>`, kèm số lần so sánh mã | Mã sai định dạng báo lỗi mã; quay lại menu |
| 3.2 Tìm dừng sớm | Chọn 2, mã | Kết quả như trên; dừng khi gặp mã lớn hơn mã cần tìm | Mã sai định dạng báo lỗi mã; quay lại menu |
| 4. Thống kê | Không cần input | In tổng kg và số người có kg > 20 | Danh sách rỗng vẫn trả tổng 0, số người 0 |
| 5. Thoát | Chọn 5 | `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` | Menu chính ngoài 1–5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Mã đặt chỗ được bỏ khoảng trắng hai đầu và đổi thành chữ in hoa trước khi kiểm tra. Mã đúng định dạng gồm 2 chữ cái ASCII và 3 chữ số ASCII. Các menu phụ nhận lựa chọn không hợp lệ thì báo lỗi và quay lại menu chính.

## 2. Luồng chương trình

1. Tạo danh sách hành khách bằng `make_passengers()` (bản sao dữ liệu mẫu).
2. Hiện menu chính và nhận lựa chọn.
3. Nếu chọn xem danh sách, hiện menu phụ; lấy toàn bộ hoặc cắt k phần tử đầu/cuối rồi in.
4. Nếu check-in, chuẩn hóa mã, kiểm tra trùng, tên và hành lý. Chỉ khi tất cả hợp lệ mới tìm vị trí và chèn hành khách.
5. Nếu tra cứu, chọn thuật toán; nhận kết quả và số lần so sánh rồi in.
6. Nếu thống kê, duyệt danh sách một lần để cộng kg và đếm hành khách vượt 20 kg.
7. Nếu thoát, in lời chào và kết thúc; nếu lựa chọn sai, báo lỗi rồi tiếp tục vòng lặp.

Mã giả check-in:

```text
chuẩn hóa và kiểm tra mã
nếu mã đã tồn tại: báo lỗi, kết thúc thao tác
nếu họ tên trống: báo lỗi, kết thúc thao tác
chuyển kg thành số nguyên; nếu không thuộc 0..40: báo lỗi
đi từ đầu danh sách đến khi mã hiện tại >= mã mới
chèn hành khách tại vị trí đó
trả về vị trí (đếm từ 1)
```

## 3. Số lần so sánh của hai cách tìm

Danh sách mẫu: `AB123`, `BK207`, `CK310`, `DN452`, `HV518`, `QT609`.

| Mã cần tìm | Tìm tuần tự | Tìm có dừng sớm |
|---|---:|---:|
| DN452 | 4 | 4 |
| CA000 | 6 | 3 |
| AA000 | 6 | 1 |
| ZZ999 | 6 | 6 |

Tìm tuần tự luôn xét hết danh sách khi không tìm thấy, nên số so sánh trường hợp xấu nhất là **O(n)**. Tìm có dừng sớm có lợi khi mã không tồn tại và nhỏ hơn một mã trong danh sách (ví dụ `AA000`, `CA000`); nếu mã nằm cuối hoặc lớn hơn tất cả mã, thuật toán vẫn phải xét n phần tử. Khi tìm thấy mã, cả hai cách dừng tại vị trí tìm thấy nên số bước bằng nhau. Trường hợp xấu nhất của tìm dừng sớm cũng là **O(n)**.

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

Để chèn, chương trình đi qua tối đa n phần tử để tìm vị trí (O(n)); thao tác chèn vào list có thể dịch chuyển tối đa n phần tử (O(n)). Tổng thời gian chèn là **O(n)**, bộ nhớ phụ O(1) ngoài phần tử hành khách mới.

`baggage_stats` chỉ dùng hai biến đếm (`total_kg`, `over_limit`) và duyệt từng hành khách một lần. Không tạo danh sách phụ, vì vậy thời gian **O(n)** và bộ nhớ phụ **O(1)**.
