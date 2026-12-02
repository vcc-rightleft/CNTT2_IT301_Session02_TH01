from don_hang import (
    make_orders,
    format_money,
    format_order,
    total_cod,
    find_order,
    add_order,
    count_by_district
)


def show_menu():
    print("\n===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def main():
    orders = make_orders()

    while True:
        show_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        ).strip()

        if choice == "1":
            # Hiển thị danh sách đơn
            for i, order in enumerate(orders, start=1):
                print(f"{i}. {format_order(order)}")

            print(
                f"Tổng: {len(orders)} đơn, "
                f"thu hộ {format_money(total_cod(orders))}"
            )

        elif choice == "2":
            code = input("Nhập mã đơn: ")
            receiver = input("Nhập người nhận: ")
            district = input("Nhập quận: ")
            cod = input("Nhập tiền thu hộ: ")

            try:
                add_order(
                    orders,
                    code,
                    receiver,
                    district,
                    cod
                )

                code = code.strip().upper()

                print(
                    f"Đã thêm đơn {code}. "
                    f"Hiện có {len(orders)} đơn."
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            code = input("Nhập mã đơn: ").strip().upper()

            order, comparisons = find_order(orders, code)

            if order is not None:
                print(
                    f"Tìm thấy: {format_order(order)} "
                    f"(đã so sánh {comparisons} mã)."
                )
            else:
                print(
                    f"Không tìm thấy đơn {code} "
                    f"(đã so sánh {comparisons} mã)."
                )

        elif choice == "4":
            district = input("Nhập tên quận: ").strip()

            count = count_by_district(orders, district)

            print(f"Quận {district} có {count} đơn.")

        elif choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()