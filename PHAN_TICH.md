# Phân tích bài 09 – Thưởng chuỗi ngày mua Bách Hóa Xanh

## 1. Quy ước dữ liệu

- `days` là list số nguyên, mỗi số là `date.toordinal()`; thứ tự tăng dần và không trùng.
- Hai ngày mua liên tiếp khi hiệu hai số thứ tự ngày bằng `1`.
- Điểm của ngày thứ `j` trong một chuỗi là `min(j, 7)`.
- `report_fast(days)` trả về bộ `(chuỗi_dài_nhất, chuỗi_hiện_tại, tổng_điểm)`. Lịch sử rỗng trả `(0, 0, 0)`.

## 2. Input/Output từng chức năng

| Chức năng | Input | Output bình thường | Trường hợp lỗi / biên |
|---|---|---|---|
| 1. Xem ngày mua gần nhất | Số nguyên dương `k` | In tối đa `k` ngày mới nhất trước, định dạng `YYYY-MM-DD` | `0`, số âm, chữ hoặc rỗng: `Lỗi: Số ngày phải là số nguyên dương`. Nếu `k` lớn hơn số ngày có, in toàn bộ lịch sử. |
| 2. Ghi ngày mua | Chuỗi ngày `YYYY-MM-DD` | Thêm ngày vào cuối list, in ngày đã ghi và chuỗi hiện tại | Sai định dạng / ngày không tồn tại như `2026-11-31`: `Lỗi: Ngày phải có dạng YYYY-MM-DD`. Ngày không sau ngày cuối: `Lỗi: Ngày mua phải sau ngày mua gần nhất (<ngày>)`. Lịch sử không đổi khi lỗi. |
| 3. Báo cáo | Không có | In chuỗi dài nhất, chuỗi hiện tại và tổng điểm | List rỗng `(0, 0, 0)`; một ngày `(1, 1, 1)`; chuỗi 10 ngày có điểm `1+2+3+4+5+6+7+7+7+7 = 49`. |
| 4. Đo hiệu năng | Không có; dùng `n=200,400,800` | In thời gian trung bình của bản cũ và bản mới; kiểm tra bản cũ với 3.000 ngày | Bản cũ với 3.000 ngày gặp `RecursionError`; bản mới xử lý 100.000 ngày trong giới hạn 1 giây theo kiểm tra. |
| 5. Thoát | Chọn `5` | `Cảm ơn quý khách. Hẹn gặp lại!` | Lựa chọn khác `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 3. Luồng chương trình

1. Tạo lịch sử ban đầu bằng `make_days()`.
2. In menu, nhận lựa chọn và xử lý bằng `if/elif`.
3. Chức năng 1 kiểm tra `k` là số nguyên dương, lấy `days[-k:]`, đảo ngược và đổi ordinal sang chuỗi ngày.
4. Chức năng 2 gọi `add_day`. Hàm kiểm tra ngày bằng `date.fromisoformat`, kiểm tra ngày phải lớn hơn ngày cuối rồi mới `append`. Lỗi được bắt tại menu để chương trình tiếp tục.
5. Chức năng 3 gọi `report_fast` và in ba giá trị.
6. Chức năng 4 gọi `benchmark((200, 400, 800))`, sau đó gọi `slow_fails(3000)`.
7. Chức năng 5 kết thúc vòng lặp.

## 4. Phân tích bản cũ `report_slow`

Với `n` phần tử, hàm gọi đệ quy một lần cho mỗi phần tử và dừng ở list rỗng, nên độ sâu đệ quy xấp xỉ `n + 1` frame.

Ở mỗi tầng, biểu thức `days[:-1]` tạo một list mới. Số phần tử bị sao chép qua tất cả tầng là:

`(n-1) + (n-2) + ... + 1 + 0 = n(n-1)/2`.

Vì vậy riêng thao tác cắt list đã tốn `O(n²)` thời gian và tổng lượng phần tử được cấp phát/copy là `O(n²)`. Ngăn xếp lời gọi dùng `O(n)` frame. Hàm `_streak_end` còn kiểm tra chuỗi kết thúc tại từng tầng; với lịch sử toàn ngày liên tiếp, phần kiểm tra này cũng có thể cộng thành `O(n²)`. Tổng thể bản cũ có thời gian `O(n²)`, bộ nhớ phụ `O(n²)` nếu tính các list con còn được giữ trong các frame, cùng `O(n)` frame đệ quy.

Python giới hạn độ sâu gọi hàm để tránh chương trình đệ quy vô hạn làm cạn tài nguyên. Khi số frame vượt ngưỡng của trình thông dịch, Python phát sinh `RecursionError`. Vì thế lịch sử 3.000 ngày vượt xa giới hạn mặc định thường dùng.

## 5. Thiết kế `report_fast`

Duyệt list đúng một lần và chỉ giữ bốn biến: ngày trước, độ dài chuỗi hiện tại, chuỗi dài nhất và tổng điểm.

- Nếu ngày hiện tại bằng ngày trước cộng một, tăng `current`.
- Nếu không, bắt đầu chuỗi mới với `current = 1`.
- Cập nhật `longest = max(longest, current)`.
- Cộng `min(current, 7)` vào `points`.

Hàm không cắt list, không đệ quy, không gọi `report_slow`, không sửa list đầu vào. Độ phức tạp thời gian `O(n)`, bộ nhớ phụ `O(1)`.

## 6. Đo hiệu năng trên máy thực hiện

Đo bằng `timeit`, `number=1`, thời gian tính bằng mili giây. Kết quả phụ thuộc CPU, phiên bản Python và tải máy; không cần trùng số mẫu trong đề.

| n | Bản cũ (ms) | Bản mới (ms) |
|---:|---:|---:|
| 200 | 0.188 | 0.017 |
| 400 | 0.509 | 0.030 |
| 800 | 5.139 | 0.060 |

Bản cũ với 3.000 ngày: **gặp `RecursionError`**. Bản mới được kiểm tra với 100.000 ngày và trả kết quả trong giới hạn 1 giây.

## 7. Nghiên cứu mở rộng: đệ quy đuôi

Đệ quy đuôi (tail recursion) là dạng đệ quy mà lời gọi đệ quy là thao tác cuối cùng của hàm; hàm không cần quay lại để tính tiếp sau khi lời gọi con trả kết quả. Ví dụ `current_streak_tail` truyền chỉ số, chuỗi hiện tại và ngày trước qua tham số tích lũy.

Một số ngôn ngữ/trình biên dịch có thể tối ưu đệ quy đuôi (tail-call optimization), biến lời gọi đó thành vòng lặp để không cần giữ thêm frame. **CPython không cam kết và không thực hiện tối ưu tail-call**: mỗi lời gọi hàm Python vẫn tạo frame thực thi mới để giữ hành vi traceback, introspection và ngữ nghĩa gọi hàm nhất quán. Do đó bản đệ quy đuôi trong `nghien_cuu.py` vẫn gặp `RecursionError` với 5.000 ngày, dù về mặt thuật toán không cần quay lui.

Tăng `sys.setrecursionlimit()` không phải cách sửa an toàn: nó chỉ nâng ngưỡng kiểm tra, không biến đệ quy thành vòng lặp và không loại bỏ số frame phải tạo. Đặt ngưỡng quá cao có thể làm tiêu thụ nhiều bộ nhớ/ngăn xếp và trong một số môi trường có nguy cơ làm tiến trình Python hoặc interpreter bị lỗi nghiêm trọng. Cách phù hợp ở bài này là đổi sang vòng lặp `report_fast`.

### Nguồn tham khảo

- Python 3 Library Reference – `sys.setrecursionlimit`: https://docs.python.org/3/library/sys.html#sys.setrecursionlimit
- Python 3 Library Reference – `sys.getrecursionlimit`: https://docs.python.org/3/library/sys.html#sys.getrecursionlimit
- Guido van Rossum, “Tail Recursion Elimination”: https://neopythonic.blogspot.com/2009/04/tail-recursion-elimination.html
