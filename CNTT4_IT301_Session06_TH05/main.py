"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""

from sao_ke import (
    make_txs,
    money,
    add_tx,
    latest_first,
    capacity_steps,
    benchmark
)

SIZES = (20000, 40000, 80000)


def show_menu():
    """In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu chính."""

    # Khởi tạo lịch sử giao dịch
    txs = make_txs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            match choice:

                # Chức năng 1: Xem sao kê gần nhất
                case "1":
                    k_text = input("Số giao dịch: ").strip()

                    try:
                        k = int(k_text)
                    except ValueError:
                        raise ValueError(
                            "Số giao dịch phải là số nguyên không âm"
                        )

                    if k < 0:
                        raise ValueError(
                            "Số giao dịch phải là số nguyên không âm"
                        )

                    # Lấy k giao dịch mới nhất
                    latest_txs = latest_first(txs, k)

                    for tx in latest_txs:
                        print(f"{tx[0]} | {tx[1]} | {money(tx[2])}")

                # Chức năng 2: Ghi giao dịch
                case "2":
                    content = input("Nội dung: ")
                    amount_text = input("Số tiền (âm là tiền ra): ")

                    # Thêm giao dịch và nhận về list giao dịch mới
                    new_tx = add_tx(txs, content, amount_text)

                    print(
                        f"Đã ghi {new_tx[0]}: {money(new_tx[2])}."
                    )

                # Chức năng 3: Quan sát dung lượng list
                case "3":
                    n_text = input("Số phần tử cần thêm (1-100): ").strip()

                    try:
                        n = int(n_text)
                    except ValueError:
                        raise ValueError(
                            "Số phần tử phải là số nguyên từ 1 đến 100"
                        )

                    if n < 1 or n > 100:
                        raise ValueError(
                            "Số phần tử phải là số nguyên từ 1 đến 100"
                        )

                    print("số phần tử | getsizeof (byte)")

                    steps = capacity_steps(n)

                    for count, size in steps:
                        print(f"{count} | {size}")

                # Chức năng 4: Đo hiệu năng
                case "4":
                    print("n | insert(0) (ms) | đọc từ cuối (ms)")

                    results = benchmark(SIZES)

                    for n, old_ms, new_ms in results:
                        print(f"{n} | {old_ms:.2f} | {new_ms:.2f}")

                # Chức năng 5: Thoát
                case "5":
                    print("Cảm ơn quý khách đã sử dụng MB Bank!")
                    break

                # Trường hợp nhập menu không hợp lệ
                case _:
                    raise ValueError(
                        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
                    )

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()