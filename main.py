"""Chương trình menu dòng lệnh hợp nhất đơn flash sale Shopee. Chạy: python main.py"""
from flash_sale import make_servers, choose, allocate, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - FLASH SALE 10:00 =====")
    print("1. Xem đơn của hai máy chủ")
    print("2. Chọn giải pháp hợp nhất")
    print("3. Xem danh sách đơn hợp nhất")
    print("4. Phân bổ hàng")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_orders(rows):
    """Có sẵn. In từng dòng "1. 10:00:01 | SP10001 | 2 sp"."""
    for k, (time, code, quantity) in enumerate(rows, 1):
        print("%d. %s | %s | %d sp" % (k, time, code, quantity))


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    server_a, server_b = make_servers()
    solution_number = "2"
    merge = choose(solution_number)

    while True:
        show_menu()
        try:
            action = input("Chọn chức năng (1-6): ").strip()
        except EOFError:
            print("Tạm biệt!")
            return

        if action == "1":
            print("Máy chủ A:")
            show_orders(server_a)
            print("Máy chủ B:")
            show_orders(server_b)
        elif action == "2":
            print("1. Nối rồi Merge sort")
            print("2. Trộn hai danh sách đã xếp")
            try:
                solution_number = input("Chọn giải pháp (1-2): ")
                merge = choose(solution_number)
                solution_number = solution_number.strip()
                print("Đang dùng giải pháp %s" % solution_number)
            except ValueError as error:
                print("Lỗi: %s" % error)
            except EOFError:
                print("Tạm biệt!")
                return
        elif action == "3":
            merged, comparisons = merge(server_a, server_b)
            show_orders(merged)
            print("Giải pháp %s: %d đơn, %d phép so sánh" %
                  (solution_number, len(merged), comparisons))
        elif action == "4":
            try:
                stock_text = input("Nhập số hàng trong kho: ")
                merged, _ = merge(server_a, server_b)
                allocations = allocate(merged, stock_text)
                for code, quantity in allocations:
                    print("%s nhận %d sp" % (code, quantity))
                print("Giao cho %d đơn" % len(allocations))
            except ValueError as error:
                print("Lỗi: %s" % error)
            except EOFError:
                print("Tạm biệt!")
                return
        elif action == "5":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms) | so sánh 1 | so sánh 2")
            for size, time_v1, time_v2, comparisons_v1, comparisons_v2 in benchmark():
                print("%d | %.1f | %.1f | %d | %d" %
                      (size, time_v1, time_v2, comparisons_v1, comparisons_v2))
        elif action == "6":
            print("Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()