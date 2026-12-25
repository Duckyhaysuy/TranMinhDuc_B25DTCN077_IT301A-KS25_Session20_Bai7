import random
import timeit


def make_servers():
    """Có sẵn. Dữ liệu mẫu: hai máy chủ, mỗi máy chủ là list (thời điểm, mã đơn, số lượng) đã xếp theo thời điểm."""
    server_a = [("10:00:01", "SP10001", 2), ("10:00:03", "SP10004", 1), ("10:00:03", "SP10005", 3), ("10:00:07", "SP10008", 1)]
    server_b = [("10:00:02", "SP10002", 1), ("10:00:03", "SP10003", 2), ("10:00:05", "SP10006", 2), ("10:00:06", "SP10007", 1)]
    return server_a, server_b


def merge_v1(server_a, server_b):
    """Giải pháp 1: nối hai máy chủ (A trước) rồi Merge sort tự viết theo thời điểm; trả (list MỚI, số phép so sánh)."""
    # Nối theo thứ tự A rồi B để phép trộn ổn định giữ A trước khi trùng thời điểm.
    rows = list(server_a) + list(server_b)
    comparisons = 0

    def merge_sort(items):
        nonlocal comparisons
        if len(items) < 2:
            return items

        middle = len(items) // 2
        left = merge_sort(items[:middle])
        right = merge_sort(items[middle:])
        merged = []
        left_index = right_index = 0

        while left_index < len(left) and right_index < len(right):
            comparisons += 1
            if left[left_index][0] <= right[right_index][0]:
                merged.append(left[left_index])
                left_index += 1
            else:
                merged.append(right[right_index])
                right_index += 1

        merged.extend(left[left_index:])
        merged.extend(right[right_index:])
        return merged

    return merge_sort(rows), comparisons


def merge_v2(server_a, server_b):
    """Giải pháp 2: cùng kết quả với merge_v1 nhưng chỉ đi qua hai máy chủ một lần (không xếp lại); trả (list MỚI, số phép so sánh)."""
    merged = []
    comparisons = 0
    index_a = index_b = 0

    while index_a < len(server_a) and index_b < len(server_b):
        comparisons += 1
        if server_a[index_a][0] <= server_b[index_b][0]:
            merged.append(server_a[index_a])
            index_a += 1
        else:
            merged.append(server_b[index_b])
            index_b += 1

    merged.extend(server_a[index_a:])
    merged.extend(server_b[index_b:])
    return merged, comparisons


def choose(which):
    """Trả hàm hợp nhất của giải pháp which ("1" hoặc "2")."""
    choice = str(which).strip()
    if choice == "1":
        return merge_v1
    if choice == "2":
        return merge_v2
    raise ValueError("Giải pháp phải là 1 hoặc 2")


def allocate(merged, stock_text):
    """Phân bổ stock sản phẩm theo thứ tự đơn: mỗi đơn nhận min(số lượng, hàng còn lại); trả list (mã đơn, số nhận) của các đơn được giao."""
    error_message = "Số hàng phải là số nguyên từ 1 đến 100000"
    try:
        stock = int(stock_text.strip())
    except (AttributeError, ValueError):
        raise ValueError(error_message) from None
    if not 1 <= stock <= 100000:
        raise ValueError(error_message)

    allocations = []
    for _, code, quantity in merged:
        received = min(quantity, stock)
        if received:
            allocations.append((code, received))
            stock -= received
        if stock == 0:
            break
    return allocations


def benchmark(sizes=(2000, 4000, 8000)):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2, so sánh giải pháp 1, so sánh giải pháp 2); hai máy chủ n/2 đơn, hạt giống 18."""
    results = []
    rng = random.Random(18)
    for size in sizes:
        server_a = make_fake_server(rng, size // 2, "A")
        server_b = make_fake_server(rng, size - size // 2, "B")

        start = timeit.default_timer()
        _, comparisons_v1 = merge_v1(server_a, server_b)
        elapsed_v1 = (timeit.default_timer() - start) * 1000

        start = timeit.default_timer()
        _, comparisons_v2 = merge_v2(server_a, server_b)
        elapsed_v2 = (timeit.default_timer() - start) * 1000

        results.append((size, elapsed_v1, elapsed_v2, comparisons_v1, comparisons_v2))
    return results


def make_fake_server(rng, count, prefix):
    """Có sẵn. Máy chủ giả: count đơn, thời điểm tăng dần (mỗi đơn cách đơn trước 0 đến 2 giây)."""
    second, out = 36000, []
    for k in range(count):
        second += rng.randint(0, 2)
        out.append(("%02d:%02d:%02d" % (second // 3600, second // 60 % 60, second % 60), prefix + "%06d" % k, rng.randint(1, 3)))
    return out