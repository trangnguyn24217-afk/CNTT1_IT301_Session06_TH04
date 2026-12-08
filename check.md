# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem quầy | Không | Mỗi thuốc `<i>. <mã> \| <tên> \| <n> hộp`, rồi `Đang lưu <size>/<capacity> ô, đã chép <copies> lần` | Bẫy 1: chỉ in `size` thuốc, không in ô trống `None` |
| 2. Nhập thuốc | Mã (str), tên (str), số hộp (str → int) | Mã đã có: `Đã cộng thêm <mã>: còn <n> hộp.`; mã mới: `Đã thêm mới <mã>: còn <n> hộp.` | `Lỗi: Mã thuốc phải có dạng LC và 3 chữ số`; `Lỗi: Số hộp phải là số nguyên dương`; `Lỗi: Tên thuốc không được để trống` (chỉ khi mã mới). Quầy giữ nguyên |
| 3. Tra cứu | Mã (str) | `Vị trí <i>: <tên>, còn <n> hộp (so sánh <k> mã).` | Không có: `Không có thuốc này (so sánh <k> mã).` |
| 4. Bán thuốc | Mã (str), số hộp (str → int) | `Đã bán <q> hộp <mã>: còn <n> hộp.` | `Lỗi: Không có thuốc <MÃ>`; `Lỗi: Số hộp phải là số nguyên dương`; `Lỗi: Không đủ hàng: còn <n> hộp`. Quầy giữ nguyên |
| 5. Thoát | Không | `Đã đóng quầy. Chúc sức khỏe!` | — |
| Menu | Lựa chọn (str) | Gọi chức năng tương ứng | Bẫy 4: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Mã được bỏ khoảng trắng và đổi sang chữ hoa trước khi kiểm tra, nên `lc102` và ` LC102 ` là cùng một thuốc. Mọi kiểm tra đều chạy xong trước khi sửa quầy, nên khi có lỗi quầy không đổi.

## 2. Luồng chương trình

```
shelf = make_shelf()
lặp:
    in menu, đọc lựa chọn
    nếu "5": in lời chào, dừng
    nếu không thuộc 1-4: in thông báo menu sai, quay lại
    thử:
        1: duyệt items(), in từng dòng, in size/capacity/copies
        2: đọc mã, tên, số hộp → receive()
             kiểm tra mã → kiểm tra số hộp → find(mã)
             có: cộng số hộp → "cộng"
             không: kiểm tra tên → append([mã, tên, số hộp]) → "thêm"
        3: đọc mã, đặt checks = 0, find(mã), in vị trí (đếm từ 1) hoặc "không có"
        4: đọc mã, số hộp → sell()
             find(mã) → không có thì lỗi → kiểm tra số hộp → không đủ thì lỗi → trừ số hộp
    bắt ValueError: in "Lỗi: <thông báo>"
    bắt EOFError: in lời chào, dừng
```

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 |

Tổng số lần chép khi thêm n thuốc: 1 + 2 + 4 + … + 2^k với 2^k < n, tức là nhỏ hơn 2n (với n = 9 là 15; với n = 100.000 là 131.071).

Vì sao thêm vào cuối vẫn nhanh tính trung bình: việc đổi vùng tốn O(n) nhưng chỉ xảy ra khi size là lũy thừa của 2, và mỗi lần gấp đôi lại có thêm từng ấy ô trống cho các lần thêm sau. Chia tổng chi phí (dưới 2n lần chép + n lần gán) cho n lần thêm được khoảng 3 thao tác mỗi lần, tức O(1) khấu hao.

## 4. Tìm theo mã và Big-O

Số lần so sánh của `find` trên quầy n thuốc (quầy mẫu n = 3):

- Mã ở đầu: 1 lần.
- Mã ở cuối: n lần (quầy mẫu: 3).
- Không có: n lần (quầy mẫu: 3; quầy 4 thuốc: 4).

| Thao tác | Big-O | Lý do |
|---|---|---|
| `append`, không đổi vùng | O(1) | Chỉ gán vào ô `_data[size]` và tăng size |
| `append`, có đổi vùng | O(n) | Tạo vùng mới gấp đôi và chép n phần tử sang |
| `append`, trung bình | O(1) khấu hao | Tổng chép khi thêm n phần tử dưới 2n |
| `find` | O(n) | Tìm tuần tự; tốt nhất 1 lần so sánh, xấu nhất n lần |
| `items` | O(n) | Đọc size ô đầu, bỏ qua ô trống |