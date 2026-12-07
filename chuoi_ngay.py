"""Nghiệp vụ thưởng chuỗi ngày mua hàng của khách thân thiết Bách Hóa Xanh.
Lịch sử là list các ngày mua (số nguyên: số thứ tự ngày, date.toordinal()), tăng dần, không trùng.
Một "chuỗi" là các ngày mua liên tiếp nhau (ngày sau = ngày trước + 1). Mỗi ngày mua được điểm bằng độ dài chuỗi
tính đến ngày đó, tối đa 7 điểm.
"""
import timeit
from datetime import date

SAMPLE_DAYS = [date(2026, 11, d).toordinal() for d in (1, 2, 3, 5, 6, 10, 11, 12, 13)]


def make_days():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_DAYS[:]


def make_big_days(n):
    """Có sẵn. Lịch sử giả lập n ngày mua."""
    start = date(2020, 1, 1).toordinal()
    return [start + k + k // 9 for k in range(n)]


def to_text(day):
    """Có sẵn. Số thứ tự ngày -> "2026-11-13"."""
    return date.fromordinal(day).isoformat()


def _streak_end(days):
    """Đếm chuỗi liên tiếp kết thúc ở ngày cuối."""
    if not days:
        return 0
    count = 1
    for index in range(len(days) - 1, 0, -1):
        if days[index] - days[index - 1] == 1:
            count += 1
        else:
            break
    return count


def report_slow(days):
    """Có sẵn. Bản cũ đang chạy, KHÔNG sửa. Trả về (chuỗi dài nhất, chuỗi hiện tại kết thúc ở ngày cuối, tổng điểm);
    lịch sử rỗng trả (0, 0, 0)."""
    if not days:
        return 0, 0, 0
    longest, _, points = report_slow(days[:-1])
    current = _streak_end(days)
    return max(longest, current), current, points + min(current, 7)


def report_fast(days):
    """Cùng kết quả với report_slow; một lượt duyệt; 100.000 ngày trong 1 giây, không RecursionError.
    Không gọi report_slow, không đổi giới hạn đệ quy, không làm đổi days."""
    if not days:
        return 0, 0, 0

    longest = 0
    current = 0
    points = 0
    previous = None

    for day in days:
        if previous is not None and day == previous + 1:
            current += 1
        else:
            current = 1

        if current > longest:
            longest = current
        points += min(current, 7)
        previous = day

    return longest, current, points


def add_day(days, text):
    """Ghi ngày mua YYYY-MM-DD vào cuối lịch sử, trả về số thứ tự ngày. Lỗi không làm đổi lịch sử."""
    value = text.strip()
    try:
        if len(value) != 10:
            raise ValueError
        new_date = date.fromisoformat(value)
        if new_date.isoformat() != value:
            raise ValueError
    except ValueError:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD")

    new_day = new_date.toordinal()
    if days and new_day <= days[-1]:
        raise ValueError(f"Ngày mua phải sau ngày mua gần nhất ({to_text(days[-1])})")

    days.append(new_day)
    return new_day


def benchmark(sizes, number=3):
    """Với từng n, đo thời gian trung bình mỗi lần chạy (ms) của bản cũ và bản mới."""
    rows = []
    for size in sizes:
        days = make_big_days(size)
        old_ms = timeit.timeit(lambda: report_slow(days), number=number) * 1000 / number
        new_ms = timeit.timeit(lambda: report_fast(days), number=number) * 1000 / number
        rows.append((size, old_ms, new_ms))
    return rows


def slow_fails(n):
    """True nếu report_slow trên make_big_days(n) gặp RecursionError."""
    try:
        report_slow(make_big_days(n))
        return False
    except RecursionError:
        return True
