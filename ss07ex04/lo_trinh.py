
"""Các hàm xử lý lộ trình Ahamove."""


def make_route():
    """Tạo lộ trình mẫu."""
    return [
        "Kho Quận 1",
        "Chợ Bến Thành",
        "Nhà thờ Đức Bà",
        "Landmark 81",
        "Thảo Điền"
    ]


def check_name(name):
    """Kiểm tra tên điểm dừng từ 1 đến 40 ký tự."""
    return isinstance(name, str) and 1 <= len(name.strip()) <= 40


def insert_stop(route, position, name):
    """Chèn điểm dừng và trả về số điểm phải dịch."""

    n = len(route)

    if not isinstance(position, int) or isinstance(position, bool) or not 1 <= position <= n + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {n + 1}")

    if not check_name(name):
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")

    index = position - 1
    route.append("")

    shifts = 0

    # Dịch các điểm từ cuối về vị trí cần chèn.
    for i in range(n, index, -1):
        route[i] = route[i - 1]
        shifts += 1

    route[index] = name.strip()

    return shifts


def remove_stop(route, position):
    """Xóa điểm dừng và trả về tên cùng số điểm phải dịch."""

    n = len(route)

    if not isinstance(position, int) or isinstance(position, bool) or not 1 <= position <= n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    index = position - 1
    removed_name = route[index]
    shifts = 0

    # Dịch các điểm phía sau về trước.
    for i in range(index, n - 1):
        route[i] = route[i + 1]
        shifts += 1

    # Xóa phần tử cuối sau khi đã dịch.
    del route[-1]

    return removed_name, shifts


def reverse_range(route, left, right):
    """Đảo đoạn bằng hai chỉ số, trả về số lần đổi chỗ."""

    swaps = 0

    while left < right:
        route[left], route[right] = route[right], route[left]
        left += 1
        right -= 1
        swaps += 1

    return swaps


def reverse_route(route):
    """Đảo ngược toàn bộ lộ trình."""

    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay trái bằng ba lần đảo đoạn, không tạo list mới."""

    n = len(route)

    if not isinstance(k, int) or isinstance(k, bool) or not 1 <= k <= n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    if k == 1:
        return 0

    swaps = 0

    # Bước 1: Đảo đoạn trước điểm k.
    swaps += reverse_range(route, 0, k - 2)

    # Bước 2: Đảo đoạn từ điểm k đến cuối.
    swaps += reverse_range(route, k - 1, n - 1)

    # Bước 3: Đảo toàn bộ danh sách.
    swaps += reverse_range(route, 0, n - 1)

    return swaps
