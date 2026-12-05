"""Nghiệp vụ gợi ý combo trong ngân sách cho quán Cơm Tấm Phúc Lộc Thọ trên GrabFood.

Thực đơn là list các món [mã món, tên món, giá (đồng)]. Một combo là một tập các món khác nhau (mỗi món nhiều nhất một phần),
không rỗng, tổng giá không vượt ngân sách. Các hàm liệt kê, đếm combo viết bằng ĐỆ QUY.
"""
import timeit

SAMPLE_MENU = [
    ["CT01", "Cơm tấm sườn", 55000], ["CT02", "Cơm tấm sườn bì chả", 69000], ["CT03", "Canh khổ qua", 25000],
    ["CT04", "Trà đá", 5000], ["CT05", "Chả trứng thêm", 15000], ["CT06", "Nước sâm", 18000], ["CT07", "Sườn thêm", 30000],
]


def make_menu():
    """Có sẵn. Trả về bản sao thực đơn mẫu."""
    return [m[:] for m in SAMPLE_MENU]


def make_big_prices(n):
    """Có sẵn. Giá n món giả lập (đồng)."""
    return [5000 + (k * 7919) % 60 * 1000 for k in range(n)]


def money(amount):
    """Có sẵn. 99000 -> "99.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_budget(text):
    """Có sẵn. Ngân sách là số nguyên từ 10.000 đến 2.000.000; sai báo ValueError."""
    text = text.strip()
    if not text.isdigit() or not 10000 <= int(text) <= 2000000:
        raise ValueError("Ngân sách phải là số nguyên từ 10.000 đến 2.000.000")
    return int(text)


def count_combos_v1(prices, budget):
    """Giải pháp 1. Số combo (tập món không rỗng) có tổng giá <= budget; prices là list giá. Không làm đổi prices."""
    # Duyệt toàn bộ 2^n tập con bằng đệ quy quay lui
    def _dfs(index, current_sum):
        if index == len(prices):
            return 1 if 0 < current_sum <= budget else 0
        # Nhánh 1: Không chọn món tại index
        without_item = _dfs(index + 1, current_sum)
        # Nhánh 2: Chọn món tại index
        with_item = _dfs(index + 1, current_sum + prices[index])
        return without_item + with_item

    return _dfs(0, 0)


def count_combos_v2(prices, budget):
    """Giải pháp 2: cùng kết quả với giải pháp 1, cách làm khác, nhanh hơn rõ rệt khi ngân sách nhỏ so với thực đơn;
    40 món, ngân sách 200.000đ trong 1 giây. Không làm đổi prices."""
    # Sắp xếp bản sao giá tăng dần để tỉa nhánh sớm khi giá món hiện tại vượt ngân sách còn lại
    sorted_prices = sorted(prices)
    n = len(sorted_prices)
    memo = {}

    def _dfs_pruned(index, remaining):
        # Tỉa nhánh: vì danh sách đã sắp tăng dần, nếu món hiện tại vượt ngân sách còn lại
        # thì tất cả các món phía sau cũng vượt -> chỉ còn đúng 1 tập con hợp lệ (không chọn thêm gì)
        if index == n or sorted_prices[index] > remaining:
            return 1

        state = (index, remaining)
        if state in memo:
            return memo[state]

        # Nhánh 1: Bỏ qua món tại index
        res = _dfs_pruned(index + 1, remaining)
        # Nhánh 2: Chọn món tại index (đã đảm bảo sorted_prices[index] <= remaining)
        res += _dfs_pruned(index + 1, remaining - sorted_prices[index])

        memo[state] = res
        return res

    # Trừ đi 1 để loại bỏ tập rỗng (không chọn món nào)
    return _dfs_pruned(0, budget) - 1


def best_combo(menu, budget):
    """Combo có tổng giá lớn nhất không vượt budget; nhiều combo cùng tổng thì chọn combo ít món hơn,
    vẫn bằng thì chọn combo có món đứng trước trong thực đơn (so lần lượt chỉ số món). Trả về list món theo thứ tự thực đơn,
    hoặc [] nếu không món nào vừa ngân sách. Đệ quy."""
    n = len(menu)

    def _is_better(cand_total, cand_indices, best_total, best_indices):
        if cand_total != best_total:
            return cand_total > best_total
        if len(cand_indices) != len(best_indices):
            return len(cand_indices) < len(best_indices)
        # So sánh lần lượt chỉ số món: danh sách chỉ số nhỏ hơn theo thứ tự từ điển là ưu tiên món đứng trước
        return cand_indices < best_indices

    def _search(index, remaining, current_total, chosen_indices):
        if index == n:
            return current_total, chosen_indices

        # Ưu tiên xét nhánh CHỌN món trước để dễ giữ thứ tự chỉ số đứng trước
        best_total, best_indices = current_total, chosen_indices
        price = menu[index][2]
        if price <= remaining:
            t_with, idx_with = _search(
                index + 1,
                remaining - price,
                current_total + price,
                chosen_indices + [index],
            )
            if _is_better(t_with, idx_with, best_total, best_indices):
                best_total, best_indices = t_with, idx_with

        # Xét nhánh KHÔNG CHỌN món tại index
        t_without, idx_without = _search(index + 1, remaining, current_total, chosen_indices)
        if _is_better(t_without, idx_without, best_total, best_indices):
            best_total, best_indices = t_without, idx_without

        return best_total, best_indices

    _, winning_indices = _search(0, budget, 0, [])
    return [menu[i] for i in winning_indices]


def benchmark(sizes, budget=150000, number=1):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    results = []
    for n in sizes:
        prices = make_big_prices(n)
        t1 = timeit.timeit(lambda: count_combos_v1(prices, budget), number=number)
        t2 = timeit.timeit(lambda: count_combos_v2(prices, budget), number=number)
        ms1 = (t1 / number) * 1000
        ms2 = (t2 / number) * 1000
        results.append((n, ms1, ms2))
    return results