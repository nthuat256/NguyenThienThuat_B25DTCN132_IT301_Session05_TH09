"""Thử nghiệm đệ quy đuôi với bài toán tính chuỗi hiện tại."""
import sys
from chuoi_ngay import make_big_days, report_fast


def current_streak_tail(days, index=0, current=0, previous=None):
    """Bản đệ quy đuôi: truyền kết quả tạm qua các tham số tích lũy."""
    if index == len(days):
        return current

    if previous is not None and days[index] == previous + 1:
        next_current = current + 1
    else:
        next_current = 1

    return current_streak_tail(days, index + 1, next_current, days[index])


if __name__ == "__main__":
    print(f"sys.getrecursionlimit(): {sys.getrecursionlimit()}")
    days = make_big_days(5000)
    try:
        print("Chuỗi hiện tại (đệ quy đuôi):", current_streak_tail(days))
    except RecursionError:
        print("Đệ quy đuôi với 5.000 ngày: gặp RecursionError")

    print("Báo cáo report_fast:", report_fast(days))
