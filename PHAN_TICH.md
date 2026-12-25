 1. Input / Output

Mỗi đơn hàng là bộ `(thời điểm, mã đơn, số lượng)`. Thời điểm có định dạng `HH:MM:SS`, nên so sánh chuỗi thời điểm hợp lệ tương đương so sánh theo thời gian. Hai máy chủ ban đầu đã xếp tăng dần theo thời điểm.

| Chức năng | Input | Output khi thành công | Trường hợp biên / lỗi |
|---|---|---|---|
| 1. Xem đơn | Không có; dùng dữ liệu `make_servers()` | In riêng danh sách A, B; mỗi dòng gồm thứ tự, thời điểm, mã, số lượng | Máy chủ rỗng thì chỉ in tiêu đề máy chủ, không lỗi |
| 2. Chọn giải pháp | Chuỗi `"1"` hoặc `"2"` | Đặt hàm hợp nhất tương ứng và in `Đang dùng giải pháp <g>` | Chuỗi khác, kể cả rỗng: in `Lỗi: Giải pháp phải là 1 hoặc 2`; tiếp tục menu |
| 3. Xem hợp nhất | Hai danh sách máy chủ và giải pháp hiện tại | In các đơn đã hợp nhất, sau đó `Giải pháp <g>: <n> đơn, <c> phép so sánh` | Danh sách rỗng hoặc một máy chủ rỗng vẫn trả list mới; không sửa dữ liệu nguồn |
| 4. Phân bổ hàng | Số hàng kho dạng chuỗi số nguyên từ 1 đến 100000 | Theo thứ tự hợp nhất, mỗi mã in số nhận; cuối cùng in số đơn được giao | Không phải số nguyên hoặc ngoài khoảng: in `Lỗi: Số hàng phải là số nguyên từ 1 đến 100000`; nếu kho hết giữa đơn, đơn đó chỉ nhận phần còn lại, các đơn sau không in |
| 5. Đo | Kích thước mặc định 2000, 4000, 8000 đơn tổng cộng | Bảng thời gian mili giây và số phép so sánh của hai giải pháp | Tạo dữ liệu có thứ tự cho cả hai máy chủ bằng hạt giống 18; không thay dữ liệu mẫu |
| 6. Thoát | Lựa chọn `6` | In `Tạm biệt!` và kết thúc | EOF cũng thoát an toàn |

Nhập menu chính ngoài `1`–`6` in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` và tiếp tục. Chương trình khởi đầu ở giải pháp 2.

 2. Luồng chương trình

1. Tạo hai máy chủ mẫu và chọn `merge_v2` mặc định.
2. Lặp: in menu, đọc lựa chọn, thực hiện đúng chức năng tương ứng.
3. Với chức năng 2, xác thực lựa chọn bằng `choose`; lỗi nghiệp vụ chỉ được in thông báo, không làm dừng vòng lặp.
4. Với chức năng 3 và 4, gọi hàm hợp nhất đang được chọn. Chức năng 4 chuyển danh sách kết quả cùng dữ liệu nhập vào `allocate`.
5. Với chức năng 5, tạo bộ dữ liệu benchmark riêng, chạy cả hai hàm, in bảng và quay lại menu.
6. Chọn 6 thì kết thúc.

Các hàm nghiệp vụ không đọc/ghi terminal; chúng nhận tham số và trả dữ liệu. Chỉ `main.py` phụ trách giao tiếp với người dùng.

 3. Hai giải pháp: ý tưởng, hình, mã giả

 Giải pháp 1 — Nối rồi Merge sort
Tạo list mới `A + B`, sau đó tự cài Merge sort ổn định theo thời điểm. Mỗi lần phần tử đầu hai nửa được so với nhau, tăng bộ đếm đúng một. Chi phí thời gian `O(n log n)`, bộ nhớ phụ `O(n)` (ngoài các lát cắt/đầu ra trung gian).

 Giải pháp 2 — Trộn hai danh sách đã xếp
Giữ một vị trí hiện tại cho mỗi máy chủ. So sánh hai đơn đầu chưa lấy, chuyển đơn sớm hơn vào kết quả; khi bằng nhau lấy A. Khi một máy chủ hết đơn, nối phần còn lại máy kia. Không sắp xếp lại. Chi phí thời gian `O(n)`, bộ nhớ kết quả `O(n)`.



 4. Số phép so sánh và tính ổn định

Với dữ liệu mẫu, giải pháp 1 thực hiện **15** phép so sánh thời điểm khi merge các tầng Merge sort; giải pháp 2 thực hiện **7** phép so sánh giữa hai đầu danh sách. Giải pháp 2 dừng so sánh khi một phía hết, phần còn lại chỉ được nối vào kết quả.

Trong giải pháp 1, thứ tự đầu vào là `A` rồi `B`. Merge sort chọn nửa trái khi hai thời điểm bằng nhau (`<=`), và việc trộn ổn định bảo toàn thứ tự tương đối ban đầu. Vì vậy, ở cùng thời điểm, đơn từ A đứng trước đơn từ B (đồng thời các đơn cùng máy chủ cũng giữ thứ tự ban đầu). Giải pháp 2 thực hiện quy tắc này trực tiếp bằng cách ưu tiên A khi bằng thời điểm.

Hai giải pháp tạo list kết quả mới, không chỉnh sửa list máy chủ. Nếu một máy chủ rỗng, kết quả vẫn là list mới và số phép so sánh của giải pháp 2 là 0. Với hai máy chủ rỗng, kết quả là `([], 0)`.

 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1: nối + Merge sort | Giải pháp 2: merge hai list |
|---|---|---|
| Tốc độ | `O(n log n)`, sắp xếp lại cả dữ liệu | `O(n)`, tận dụng thứ tự có sẵn |
| Bộ nhớ | `O(n)` và có các list trung gian khi chia/trộn | `O(n)` cho kết quả, không tạo cấu trúc sắp xếp trung gian |
| Độ dễ đọc | Cần hiểu chia để trị và merge ổn định | Vòng lặp hai chỉ số ngắn, trực tiếp |
| Dễ bảo trì | Cần giữ đúng tính ổn định và đệ quy | Ít nhánh; quy tắc đồng thời thể hiện rõ |
| Phù hợp bối cảnh | Hữu ích khi dữ liệu đầu vào chưa được xếp | Phù hợp nhất vì mỗi máy chủ đã ghi đơn theo thời gian |

Số đo dưới đây được tạo từ chức năng 5 trên máy chạy bài; thời gian thực tế thay đổi theo máy và tải hệ thống:

```text
n | giải pháp 1 (ms) | giải pháp 2 (ms) | so sánh 1 | so sánh 2
2000 | 2.4 | 0.2 | 11795 | 1931
4000 | 5.4 | 0.5 | 25709 | 3981
8000 | 11.2 | 1.1 | 55445 | 7989
```

Môi trường đo: Python 3.15.2 trên máy phát triển này; thời gian ghi nhận một lần chạy chức năng benchmark và có thể dao động theo tải máy. Bộ số ngẫu nhiên được khởi tạo bằng hạt giống 18.

 6. Lựa chọn

Chọn giải pháp 2 mặc định: đầu vào thỏa điều kiện đã xếp, nên tuyến tính nhanh hơn, ít công việc hơn, đồng thời quy tắc ưu tiên máy chủ A được viết tường minh. Giải pháp 1 vẫn cần khi một nguồn gửi dữ liệu chưa xếp hoặc khi cần sắp xếp lại một tập hợp chung không còn bảo đảm thứ tự ban đầu; trong trường hợp đó, tính ổn định vẫn bảo đảm tie-break theo thứ tự nối A trước B.