SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    return [order.copy() for order in SAMPLE_ORDERS]


def format_money(amount):
    # Định dạng tiền theo kiểu Việt Nam
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    return (
        f"{order[0]} | {order[1]} | "
        f"{order[2]} | {format_money(order[3])}"
    )


def total_cod(orders):
    # Duyệt n đơn, thời gian O(n), bộ nhớ phụ O(1)
    total = 0

    for order in orders:
        total += order[3]

    return total


def find_order(orders, code):
    code = code.strip().upper()
    comparisons = 0

    # Tìm kiếm tuần tự: O(n)
    for order in orders:
        comparisons += 1

        if order[0].strip().upper() == code:
            return order, comparisons

    return None, comparisons


def add_order(orders, code, receiver, district, cod):
    # Chuẩn hóa dữ liệu đầu vào
    code = code.strip().upper()
    receiver = receiver.strip()
    district = district.strip()

    # Kiểm tra mã đơn
    if not code:
        raise ValueError("Mã đơn không được để trống.")

    existing_order, _ = find_order(orders, code)

    if existing_order is not None:
        raise ValueError("Mã đơn đã tồn tại.")

    # Kiểm tra người nhận
    if not receiver:
        raise ValueError("Người nhận không được để trống.")

    # Kiểm tra quận
    if not district:
        raise ValueError("Quận không được để trống.")

    # Kiểm tra tiền thu hộ
    if type(cod) is int:
        amount = cod

    elif isinstance(cod, str):
        try:
            amount = int(cod.strip())
        except ValueError:
            raise ValueError(
                "Tiền thu hộ phải là số nguyên không âm."
            )
    else:
        raise ValueError(
            "Tiền thu hộ phải là số nguyên không âm."
        )

    if amount < 0:
        raise ValueError(
            "Tiền thu hộ phải là số nguyên không âm."
        )

    # Chỉ thêm sau khi tất cả dữ liệu hợp lệ
    orders.append([code, receiver, district, amount])


def count_by_district(orders, district):
    district = district.strip().casefold()
    count = 0

    # Duyệt toàn bộ danh sách: O(n)
    for order in orders:
        if order[2].strip().casefold() == district:
            count += 1

    return count