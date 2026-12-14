# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng | Input | Output và lỗi |
|---|---|---|
| 1. Xem sao kê | `k`: số nguyên không âm | In k giao dịch mới nhất trước. k lớn thì in tất cả; lịch sử rỗng thì không in. k sai: báo lỗi. |
| 2. Ghi giao dịch | Nội dung, số tiền dạng chuỗi | Tạo mã tự động, thêm giao dịch. Nội dung trống hoặc tiền sai: báo lỗi theo yêu cầu. |
| 3. Dung lượng list | `n`: số nguyên từ 1–100 | In các mốc dung lượng. n sai: `Lỗi: Số phần tử phải là số nguyên từ 1 đến 100`. |
| 4. Benchmark | n = 20.000, 40.000, 80.000 | In thời gian chạy hai phương pháp (ms). |
| 5. Thoát | Chọn 5 | In lời cảm ơn và kết thúc. |

## 2. Luồng chương trình

1. Khởi tạo lịch sử bằng `make_txs()`.
2. Hiển thị menu và nhận lựa chọn.
3. Dùng `match case` xử lý chức năng.
4. Kiểm tra dữ liệu, gọi hàm nghiệp vụ và in kết quả.
5. Nếu có lỗi, in thông báo rồi quay lại menu.
6. Chọn 5 để kết thúc.

## 3. insert(0) và đọc từ cuối

Môi trường đo: Python 3.13.5, Linux.

| n | insert(0) (ms) | Đọc từ cuối (ms) |
|---|---:|---:|
| 20.000 | 54.43 | 0.60 |
| 40.000 | 174.32 | 1.04 |
| 80.000 | 661.29 | 2.36 |

- `statement_slow`: O(n²), vì mỗi lần `insert(0)` phải dịch các phần tử cũ.
- `latest_first`: O(n), vì duyệt ngược bằng chỉ số và `append`.
- Khi n tăng gấp đôi, bản cũ tăng khoảng 3–4 lần, bản mới tăng khoảng 1.7–2.3 lần.
- Đọc từ cuối nhanh hơn đáng kể so với `insert(0)`.

## 4. Mốc dung lượng list (n = 40)

| Số phần tử | getsizeof (byte) | Tăng thêm |
|---|---:|---:|
| 0 | 56 | - |
| 1 | 88 | 32 |
| 5 | 120 | 32 |
| 9 | 184 | 64 |
| 17 | 248 | 64 |
| 25 | 312 | 64 |
| 33 | 376 | 64 |

Vì sao append tính trung bình vẫn nhanh:

`append()` có độ phức tạp O(1) trung bình. Khi list đầy, Python cấp phát vùng nhớ lớn hơn và sao chép các tham chiếu sang vùng mới. Việc này không xảy ra ở mọi lần thêm nên chi phí được phân bổ qua nhiều lần `append()`.