
# PHÂN TÍCH AHAMOVE ROUTE CLI

## 1. Input và Output

### Chức năng 1: Xem lộ trình
- Input: Danh sách điểm dừng.
- Output: Các điểm dừng được đánh số và nối bằng dấu ->.
- Trường hợp danh sách rỗng: Thông báo lộ trình trống.

### Chức năng 2: Chèn điểm dừng
- Input: Vị trí chèn và tên điểm dừng.
- Output: Danh sách mới và số điểm đã dịch.
- Vị trí hợp lệ từ 1 đến n + 1.
- Tên điểm dừng phải có từ 1 đến 40 ký tự.
- Chèn đầu: Dịch n điểm.
- Chèn giữa: Dịch các điểm từ vị trí chèn đến cuối.
- Chèn cuối: Dịch 0 điểm.

### Chức năng 3: Xóa điểm dừng
- Input: Vị trí cần xóa.
- Output: Tên điểm bị xóa và số điểm đã dịch.
- Vị trí hợp lệ từ 1 đến n.
- Danh sách rỗng: Báo lỗi vị trí từ 1 đến 0.
- Xóa đầu: Dịch n - 1 điểm.
- Xóa cuối: Dịch 0 điểm.

### Chức năng 4: Sắp lại lộ trình
- Lựa chọn 1: Đảo ngược toàn bộ danh sách.
- Lựa chọn 2: Xoay lộ trình để điểm thứ k trở thành điểm đầu.
- Output: Danh sách mới và số lần đổi chỗ.

### Chức năng 5: Thoát
- Input: Chọn số 5.
- Output: In thông báo kết thúc chương trình.

## 2. Bảng số điểm phải dịch

Với danh sách có n điểm dừng, vị trí i:

| Vị trí | Chèn | Xóa |
|---|---:|---:|
| Đầu (i = 1) | n | n - 1 |
| Giữa | n - i + 1 | n - i |
| Cuối (i = n hoặc n + 1) | 0 | 0 |

Độ phức tạp:
- Xem lộ trình: O(n).
- Chèn điểm: O(n).
- Xóa điểm: O(n).
- Đảo ngược: O(n).
- Xoay lộ trình: O(n).

## 3. Chạy tay rotate_route với k = 3

Danh sách ban đầu:

[A, B, C, D, E]

Mục tiêu:

[C, D, E, A, B]

### Bước 1: Đảo đoạn trước k

Đảo đoạn [A, B]:

[A, B, C, D, E]

Sau khi đảo:

[B, A, C, D, E]

Số lần đổi chỗ: 1.

### Bước 2: Đảo đoạn từ k đến cuối

Đảo đoạn [C, D, E]:

[B, A, C, D, E]

Sau khi đảo:

[B, A, E, D, C]

Số lần đổi chỗ: 1.

### Bước 3: Đảo toàn bộ danh sách

[B, A, E, D, C]

Sau khi đảo:

[C, D, E, A, B]

Số lần đổi chỗ: 2.

Tổng số lần đổi chỗ:

1 + 1 + 2 = 4 lần.

## 4. Vì sao ba lần đảo cho kết quả đúng?

Gọi:
- A là đoạn các điểm trước vị trí k.
- B là đoạn bắt đầu từ vị trí k đến cuối.

Danh sách ban đầu:

[A, B]

Sau khi đảo riêng hai đoạn:

[reverse(A), reverse(B)]

Sau khi đảo toàn bộ:

[B, A]

Thứ tự bên trong từng đoạn được khôi phục, đồng thời hai đoạn đổi vị trí cho nhau.

Vì vậy điểm thứ k trở thành điểm đầu tiên.

## 5. Số lần đổi chỗ

Với n điểm và vị trí bắt đầu k:

- Đảo đoạn thứ nhất: floor((k - 1) / 2).
- Đảo đoạn thứ hai: floor((n - k + 1) / 2).
- Đảo toàn bộ: floor(n / 2).

Tổng số lần đổi chỗ:

floor((k - 1) / 2)
+ floor((n - k + 1) / 2)
+ floor(n / 2).

Độ phức tạp thời gian: O(n).

Bộ nhớ phụ: O(1).

## 6. So sánh với cách slicing

Cách slicing tạo danh sách mới để lưu kết quả, cần O(n) bộ nhớ phụ.

Cách ba lần đảo sử dụng hai chỉ số để đổi chỗ trực tiếp trên danh sách ban đầu, không tạo danh sách mới.

Bộ nhớ phụ chỉ là O(1).

Do đó cách ba lần đảo phù hợp với lộ trình có hàng trăm nghìn điểm dừng.
