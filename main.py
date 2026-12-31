"""Chương trình menu dòng lệnh đếm ngày kỷ lục lượng sạc VinFast. Chạy: python main.py"""
from ngay_ky_luc import make_energy, parse_number, records_v1, records_v2, choose, add_day, compare, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINFAST - NGÀY KỶ LỤC LƯỢNG SẠC =====")
    print("1. Xem lượng sạc từng ngày")
    print("2. Chọn giải pháp")
    print("3. Tìm các ngày kỷ lục")
    print("4. Thêm ngày mới")
    print("5. Đối chiếu hai giải pháp")
    print("6. Đo so sánh hai giải pháp")
    print("7. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    energy = make_energy()
    solution = "2"
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-7): ").strip()
            if choice == "1":
                print("Lượng sạc (kWh): " + ", ".join(str(value) for value in energy))
                print("Có %d ngày" % len(energy))
            elif choice == "2":
                print("1. Vét cạn (so với từng ngày trước)")
                print("2. Một lượt (nhớ lượng sạc lớn nhất)")
                text = input("Chọn giải pháp (1-2): ")
                choose(text)  # sai thì báo lỗi, giữ giải pháp cũ
                solution = text.strip()
                print("Đang dùng giải pháp %s" % solution)
            elif choice == "3":
                days = choose(solution)(energy)
                names = ", ".join("ngày %d" % day for day in days) or "không có"
                print("Có %d ngày kỷ lục: %s" % (len(days), names))
            elif choice == "4":
                day = add_day(energy, input("Lượng sạc ngày mới (kWh): "))
                print("Đã thêm ngày %d: %d kWh" % (day, energy[-1]))
            elif choice == "5":
                seed = parse_number(input("Hạt giống (0-9999): "), 0, 9999, "Hạt giống")
                rounds = parse_number(input("Số bộ (1-5000): "), 1, 5000, "Số bộ")
                wrong, case = compare(records_v1, records_v2, seed, rounds)
                if wrong == 0:
                    print("Hạt giống %d: hai giải pháp khớp cả %d bộ" % (seed, rounds))
                else:
                    print("Hạt giống %d: lệch %d/%d bộ, bộ lệch đầu tiên %s" % (seed, wrong, rounds, case))
            elif choice == "6":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for size, first_ms, second_ms in benchmark():
                    print("n=%d | %.1f | %.2f" % (size, first_ms, second_ms))
            elif choice == "7":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7.")
        except ValueError as error:
            print("Lỗi: %s" % error)
        except (EOFError, KeyboardInterrupt):
            print()
            print("Tạm biệt!")
            break


if __name__ == "__main__":
    main()
