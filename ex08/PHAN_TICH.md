# Phân tích và thiết kế: gợi ý combo GrabFood

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem thực đơn** | Không cần nhập | In từng món theo định dạng: `<Mã> | <Tên món> | <Giá>` | Không có bẫy nhập liệu. |
| **2. Gợi ý combo sát ngân sách** | Ngân sách `raw_budget` (`str` số nguyên từ `10.000` đến `2.000.000`) | Tìm combo tổng giá lớn nhất $\le$ ngân sách (ưu tiên ít món hơn, sau đó ưu tiên món đứng trước): `Combo <tổng> (<k> món): <tên món>, ...` | - Ngân sách nhỏ hơn món rẻ nhất: `Không có món nào vừa ngân sách.`<br>- Ngân sách sai định dạng/ngoài khoảng: `Lỗi: Ngân sách phải là số nguyên từ 10.000 đến 2.000.000` |
| **3. Đếm số combo trong ngân sách** | Menu phụ `sub_choice` (`str`: `"1"` hoặc `"2"`), ngân sách (`str` số nguyên `10.000`–`2.000.000`) | Đếm số tập món khác rỗng có tổng giá $\le$ ngân sách: `Có <k> combo trong <ngân sách>.` | - Menu phụ sai: `Lựa chọn không hợp lệ.`<br>- Ngân sách sai: `Lỗi: Ngân sách phải là số nguyên từ 10.000 đến 2.000.000`<br>- Không có món vừa ngân sách: `Có 0 combo trong <ngân sách>.` |
| **4. Đo so sánh hai giải pháp** | Không cần nhập (dùng `SIZES = (16, 18, 20)`, `budget = 150000`) | Bảng so sánh thời gian (ms) giữa Giải pháp 1 và Giải pháp 2. | Không có bẫy nhập liệu. |
| **Menu chính** | Lựa chọn `choice` (`str`: `"1"`–`"5"`) | Điều hướng vào chức năng tương ứng; chọn `"5"` in lời chào và thoát. | - Nhập ngoài `"1"`–`"5"`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
1. Khởi tạo menu = make_menu() gồm 7 món ăn mẫu của quán Cơm Tấm Phúc Lộc Thọ.
2. Lặp vô tận:
   - Hiển thị menu chính (1..5) và nhận lựa chọn choice.
   - Nếu choice == "1": gọi view_menu(menu) để in danh sách thực đơn.
   - Nếu choice == "2": gọi suggest_menu(menu) -> kiểm tra ngân sách qua parse_budget() trong khối try-except -> gọi đệ quy best_combo() để tìm phương án tối ưu.
   - Nếu choice == "3": gọi count_menu(menu) -> chọn v1 hoặc v2 -> kiểm tra ngân sách và in tổng số combo hợp lệ.
   - Nếu choice == "4": gọi benchmark_menu() đo thời gian thực thi hai giải pháp với n = 16, 18, 20.
   - Nếu choice == "5": in thông báo tạm biệt và thoát vòng lặp.
   - Trường hợp khác: báo lỗi nhập sai menu chính và lặp lại.