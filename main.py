"""Menu quản lý chuỗi ngày mua hàng Bách Hóa Xanh."""
from chuoi_ngay import add_day, benchmark, make_days, report_fast, slow_fails, to_text


def show_menu():
    """In menu chính."""
    print("===== BÁCH HÓA XANH - THƯỞNG CHUỖI NGÀY MUA =====")
    print("1. Xem các ngày mua gần nhất")
    print("2. Ghi ngày mua")
    print("3. Báo cáo chuỗi và điểm thưởng")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Chạy chương trình đến khi người dùng chọn thoát."""
    days = make_days()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            try:
                count = int(input("Số ngày cần xem: ").strip())
                if count <= 0:
                    raise ValueError
            except ValueError:
                print("Lỗi: Số ngày phải là số nguyên dương")
                continue

            latest = days[-count:][::-1]
            print(", ".join(to_text(day) for day in latest))

        elif choice == "2":
            value = input("Ngày mua (YYYY-MM-DD): ")
            try:
                new_day = add_day(days, value)
                current = report_fast(days)[1]
                print(f"Đã ghi {to_text(new_day)}. Chuỗi hiện tại: {current} ngày.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            longest, current, points = report_fast(days)
            print(f"Chuỗi dài nhất: {longest} ngày | Chuỗi hiện tại: {current} ngày | Điểm thưởng: {points}")

        elif choice == "4":
            print("n | bản cũ (ms) | bản mới (ms)")
            for size, old_ms, new_ms in benchmark((200, 400, 800)):
                print(f"{size} | {old_ms:.3f} | {new_ms:.3f}")
            result = "gặp RecursionError" if slow_fails(3000) else "không gặp RecursionError"
            print(f"Bản cũ với 3000 ngày: {result}")

        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print()


if __name__ == "__main__":
    main()
