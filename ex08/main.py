"""Chương trình menu dòng lệnh gợi ý combo GrabFood. Chạy: python main.py"""
from combo import make_menu, money, parse_budget, count_combos_v1, count_combos_v2, best_combo, benchmark

SIZES = (16, 18, 20)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GRABFOOD - CƠM TẤM PHÚC LỘC THỌ =====")
    print("1. Xem thực đơn")
    print("2. Gợi ý combo sát ngân sách")
    print("3. Đếm số combo trong ngân sách")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(menu):
    """Chức năng 1: hiển thị toàn bộ danh sách món ăn trong thực đơn."""
    for item in menu:
        print(f"{item[0]} | {item[1]} | {money(item[2])}")


def suggest_menu(menu):
    """Chức năng 2: hỏi ngân sách và gợi ý combo tối ưu sát ngân sách."""
    raw_budget = input("Ngân sách (đồng): ")
    try:
        budget = parse_budget(raw_budget)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return

    chosen = best_combo(menu, budget)
    if not chosen:
        print("Không có món nào vừa ngân sách.")
    else:
        total_price = sum(item[2] for item in chosen)
        names = ", ".join(item[1] for item in chosen)
        print(f"Combo {money(total_price)} ({len(chosen)} món): {names}")


def count_menu(menu):
    """Chức năng 3: chọn giải pháp 1 hoặc 2 và đếm số combo hợp lệ trong ngân sách."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    sub_choice = input("Chọn giải pháp: ").strip()
    if sub_choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    raw_budget = input("Ngân sách (đồng): ")
    try:
        budget = parse_budget(raw_budget)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return

    prices = [item[2] for item in menu]
    total_combos = count_combos_v1(prices, budget) if sub_choice == "1" else count_combos_v2(prices, budget)
    print(f"Có {total_combos} combo trong {money(budget)}.")


def benchmark_menu():
    """Chức năng 4: đo thời gian thực thi hai giải pháp với n = 16, 18, 20 món."""
    results = benchmark(SIZES)
    print("số món | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n, ms1, ms2 in results:
        print(f"{n} | {ms1:.1f} | {ms2:.2f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    menu = make_menu()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(menu)
        elif choice == "2":
            suggest_menu(menu)
        elif choice == "3":
            count_menu(menu)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Cảm ơn đã sử dụng hệ thống. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()