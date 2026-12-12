
from lo_trinh import (
    make_route,
    check_name,
    insert_stop,
    remove_stop,
    reverse_route,
    rotate_route
)


def show_route(route):
    """Hiển thị danh sách điểm dừng."""

    if not route:
        print("Lộ trình đang trống.")
        return

    result = []

    for i in range(len(route)):
        result.append(f"{i + 1}. {route[i]}")

    print(" -> ".join(result))


def read_position(message, minimum, maximum):
    """Đọc và kiểm tra vị trí nhập vào."""

    value = input(message).strip()

    try:
        position = int(value)
    except ValueError:
        print("Lỗi: Vị trí phải là số nguyên")
        return None

    if position < minimum or position > maximum:
        print(f"Lỗi: Vị trí phải từ {minimum} đến {maximum}")
        return None

    return position


def main():
    route = make_route()

    while True:
        print("\n===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
        print("1. Xem lộ trình")
        print("2. Chèn điểm dừng")
        print("3. Xóa điểm dừng")
        print("4. Sắp lại lộ trình")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        # Chức năng 1: Xem lộ trình
        if choice == "1":
            show_route(route)

        # Chức năng 2: Chèn điểm dừng
        elif choice == "2":
            position = read_position(
                "Vị trí chèn: ",
                1,
                len(route) + 1
            )

            if position is None:
                continue

            name = input("Tên điểm dừng: ")

            if not check_name(name):
                print(
                    "Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự"
                )
                continue

            shifts = insert_stop(route, position, name)

            print(
                f"Đã chèn vào vị trí {position} "
                f"(dịch {shifts} điểm)."
            )

        # Chức năng 3: Xóa điểm dừng
        elif choice == "3":
            if not route:
                print("Lỗi: Vị trí phải từ 1 đến 0")
                continue

            position = read_position(
                "Vị trí xóa: ",
                1,
                len(route)
            )

            if position is None:
                continue

            name, shifts = remove_stop(route, position)

            print(
                f"Đã xóa {name} (dịch {shifts} điểm)."
            )

        # Chức năng 4: Sắp lại lộ trình
        elif choice == "4":
            print("\n===== SẮP LẠI LỘ TRÌNH =====")
            print("1. Đảo ngược lộ trình")
            print("2. Bắt đầu từ điểm thứ k")

            sub_choice = input("Chọn chức năng (1-2): ").strip()

            if sub_choice == "1":
                swaps = reverse_route(route)

                print(
                    f"Đã đảo ngược ({swaps} lần đổi chỗ)."
                )

            elif sub_choice == "2":
                k = read_position(
                    "Vị trí bắt đầu: ",
                    1,
                    len(route)
                )

                if k is None:
                    continue

                swaps = rotate_route(route, k)

                print(
                    f"Đã xoay ({swaps} lần đổi chỗ)."
                )

            else:
                print("Lựa chọn không hợp lệ.")

        # Chức năng 5: Thoát
        elif choice == "5":
            print("Chúc tài xế giao hàng thuận lợi!")
            break

        # Menu chính nhập sai
        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
