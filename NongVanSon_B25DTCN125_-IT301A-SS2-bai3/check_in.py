"""Nghiệp vụ danh sách hành khách check-in chuyến VJ123 của Vietjet Air."""

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20


def make_passengers():
    """Có sẵn. Trả về bản sao danh sách mẫu (đã xếp tăng dần theo mã)."""
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    """Có sẵn. "AB123 | Nguyễn Minh An | 15 kg"."""
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    """Chuẩn hóa mã; sai định dạng thì báo ValueError."""
    code = text.strip().upper()
    if len(code) != 5 or not (code[:2].isalpha() and code[:2].isascii() and code[2:].isdigit() and code[2:].isascii()):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return code


def parse_count(text):
    """Đổi chuỗi thành số nguyên dương."""
    try:
        count = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số hành khách phải là số nguyên dương")
    if count <= 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return count


def first_k(passengers, k):
    """Trả về tối đa k hành khách đầu, không đổi danh sách gốc."""
    return passengers[:k]


def last_k(passengers, k):
    """Trả về tối đa k hành khách cuối, giữ nguyên thứ tự."""
    if k >= len(passengers):
        return passengers[:]
    if k <= 0:
        return []
    return passengers[-k:]


def find_linear(passengers, code):
    """Tìm toàn bộ danh sách tuần tự và đếm số mã đã so sánh."""
    for index, passenger in enumerate(passengers, start=1):
        if passenger[0] == code:
            return passenger, index
    return None, len(passengers)


def find_early_stop(passengers, code):
    """Tìm tuần tự, dừng khi mã hiện tại đã lớn hơn mã cần tìm."""
    comparisons = 0
    for passenger in passengers:
        comparisons += 1
        if passenger[0] == code:
            return passenger, comparisons
        if passenger[0] > code:
            return None, comparisons
    return None, comparisons


def check_in(passengers, code_text, name, kg_text):
    """Thêm hành khách đúng thứ tự; dữ liệu sai không làm đổi danh sách."""
    code = normalize_code(code_text)
    found, _ = find_early_stop(passengers, code)
    if found is not None:
        raise ValueError(f"Mã đặt chỗ {code} đã check-in")
    if not name.strip():
        raise ValueError("Họ tên không được để trống")
    try:
        kg = int(kg_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")
    if kg < 0 or kg > 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")

    passenger = [code, name.strip(), kg]
    index = 0
    while index < len(passengers) and passengers[index][0] < code:
        index += 1
    passengers.insert(index, passenger)
    return index + 1


def baggage_stats(passengers):
    """Tính tổng hành lý và số người vượt ngưỡng, không tạo list phụ."""
    total_kg = 0
    over_limit = 0
    for passenger in passengers:
        total_kg += passenger[2]
        if passenger[2] > BAGGAGE_LIMIT:
            over_limit += 1
    return total_kg, over_limit
