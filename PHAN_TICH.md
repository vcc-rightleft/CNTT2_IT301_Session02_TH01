# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Danh sách đơn hàng (list 2 chiều) | Danh sách đơn, số lượng và tổng tiền thu hộ | Danh sách rỗng: Tổng: 0 đơn, thu hộ 0đ |
| 2 | Mã đơn, người nhận, quận (str), tiền thu hộ (int hoặc chuỗi nhập từ bàn phím) | Đã thêm đơn <mã>. Hiện có <n> đơn. | Lỗi: <thông báo lỗi>. Danh sách giữ nguyên |
| 3 | Mã đơn (str) | Thông tin đơn tìm thấy và số lần so sánh mã | Không tìm thấy đơn <mã> (đã so sánh n mã). |
| 4 | Tên quận (str) | Quận <tên> có <k> đơn. | Không phân biệt hoa thường, nếu không có đơn thì k = 0 |
| Menu | Lựa chọn từ 1 đến 5 (str) | Thực hiện chức năng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |


## 2. Luồng chương trình

```text
BẮT ĐẦU

    Khởi tạo danh sách bằng make_orders()

    LẶP LIÊN TỤC:

        Hiển thị menu
        Nhập lựa chọn

        NẾU lựa chọn là 1:
            Duyệt danh sách đơn hàng
            Hiển thị từng đơn
            Tính tổng tiền thu hộ
            In số đơn và tổng tiền

        NẾU lựa chọn là 2:
            Nhập mã đơn
            Nhập người nhận
            Nhập quận
            Nhập tiền thu hộ

            Chuẩn hóa và kiểm tra dữ liệu

            NẾU dữ liệu hợp lệ:
                Thêm đơn vào cuối danh sách
                In thông báo thành công
            NGƯỢC LẠI:
                In thông báo lỗi
                Giữ nguyên danh sách

        NẾU lựa chọn là 3:
            Nhập mã đơn
            Chuẩn hóa mã đơn
            Tìm kiếm tuần tự từ đầu danh sách
            Tăng biến đếm sau mỗi lần so sánh

            NẾU tìm thấy:
                In thông tin đơn và số lần so sánh
            NGƯỢC LẠI:
                In thông báo không tìm thấy
                In số lần so sánh

        NẾU lựa chọn là 4:
            Nhập tên quận
            Duyệt toàn bộ danh sách
            Đếm các đơn thuộc quận cần tìm
            In kết quả

        NẾU lựa chọn là 5:
            In thông báo tạm biệt
            Thoát vòng lặp

        NẾU lựa chọn không hợp lệ:
            In thông báo lỗi

        Quay lại menu chính nếu chưa chọn thoát

KẾT THÚC
```

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | GH1001: 1 lần | 1 lần |
| Mã ở cuối | GH1005: 5 lần | n lần |
| Mã không có | GH9999: 5 lần | n lần |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem danh sách và tổng tiền | O(n) | Phải duyệt toàn bộ danh sách để hiển thị và tính tổng tiền |
| 2. Thêm đơn | O(n) | Phải kiểm tra mã trùng trước khi thêm đơn mới |
| 3. Tra cứu đơn | O(n) | Trường hợp xấu nhất phải so sánh với toàn bộ n đơn |
| 4. Đếm đơn theo quận | O(n) | Phải duyệt toàn bộ danh sách để đếm chính xác |

