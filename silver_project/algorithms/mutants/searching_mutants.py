"""
searching_mutants.py — جهش‌های AOR برای searching.py (فصل 9)

هر تابع یک کپی کامل از binary_search است با دقیقاً یک تغییر حسابی.
خط تغییر یافته با # MUTANT علامت‌گذاری شده است.
"""
# get_item_value مستقیماً از ماژول اصلی import می‌شود — کپی نمی‌شود
from algorithms.utils import get_item_value


# ════════════════════════════════════════════════════════════════════
# binary_search — جهش‌های AOR روی محاسبه mid و حرکت left/right
# ════════════════════════════════════════════════════════════════════

def binary_search_m01(items, query, key="title"):
    """
    M-AOR-BN-01: (left + right) // 2  →  (left - right) // 2
    اثر: mid منفی می‌شود → ایندکس منفی پایتون → عنصر اشتباه یا -1 برمی‌گردد
    وضعیت: KILLED (خروجی اشتباه)
    """
    if not query or not items:
        return -1
    left, right = 0, len(items) - 1
    while left <= right:
        mid = (left - right) // 2            # MUTANT: - به‌جای +
        val = get_item_value(items[mid], key)
        if val == query:
            return mid
        if val < query:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def binary_search_m02(items, query, key="title"):
    """
    M-AOR-BN-02: (left + right) // 2  →  (left + right) * 2
    اثر: mid = (0 + n-1)*2 بسیار بزرگ‌تر از اندیس مجاز → IndexError
    وضعیت: KILLED (IndexError)
    """
    if not query or not items:
        return -1
    left, right = 0, len(items) - 1
    while left <= right:
        mid = (left + right) * 2             # MUTANT: * به‌جای //
        val = get_item_value(items[mid], key)
        if val == query:
            return mid
        if val < query:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def binary_search_m03(items, query, key="title"):
    """
    M-AOR-BN-03: (left + right) // 2  →  (left + right + 1) // 2  (تقسیم سقفی)
    اثر: تقسیم سقفی به‌جای کفی — هر دو پیاده‌سازی معتبر binary search هستند
          نتیجه نهایی برای هر جستجو یکسان است.
    وضعیت: EQUIVALENT — خروجی برابر با تابع اصلی
    """
    if not query or not items:
        return -1
    left, right = 0, len(items) - 1
    while left <= right:
        mid = (left + right + 1) // 2       # MUTANT: +1 اضافه
        val = get_item_value(items[mid], key)
        if val == query:
            return mid
        if val < query:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def binary_search_m04(items, query, key="title"):
    """
    M-AOR-BN-04: left = mid + 1  →  left = mid - 1
    اثر: وقتی عنصر هدف در سمت راست mid است، جهش left را به چپ می‌برد.
          حالت پایدار: left=1,right=n-1,mid=1 → left=0 → تکرار بی‌نهایت
    وضعیت: KILLED (حلقه بی‌نهایت برای جستجوی عناصر سمت راست)
    """
    if not query or not items:
        return -1
    left, right = 0, len(items) - 1
    while left <= right:
        mid = (left + right) // 2
        val = get_item_value(items[mid], key)
        if val == query:
            return mid
        if val < query:
            left = mid - 1                   # MUTANT: - به‌جای +
        else:
            right = mid - 1
    return -1


def binary_search_m05(items, query, key="title"):
    """
    M-AOR-BN-05: right = mid - 1  →  right = mid + 1
    اثر: وقتی عنصر هدف در سمت چپ mid است، جهش right را به راست می‌برد.
          حالت پایدار: left=0,right=mid+1,mid=... → تکرار بی‌نهایت
    وضعیت: KILLED (حلقه بی‌نهایت برای جستجوی عناصر سمت چپ)
    """
    if not query or not items:
        return -1
    left, right = 0, len(items) - 1
    while left <= right:
        mid = (left + right) // 2
        val = get_item_value(items[mid], key)
        if val == query:
            return mid
        if val < query:
            left = mid + 1
        else:
            right = mid + 1                  # MUTANT: + به‌جای -
    return -1


# ════════════════════════════════════════════════════════════════════
# jump_search — جهش AOR روی prev + step
# ════════════════════════════════════════════════════════════════════

def jump_search_m01(items, query, key="title"):
    """
    M-AOR-JS-01: prev += step  →  prev -= step
    اثر: prev به عقب می‌رود → block پیدا نمی‌شود → -1
    وضعیت: KILLED
    """
    if not query or not items:
        return -1
    query_lower = str(query).lower()
    n = len(items)
    step = int(n ** 0.5)
    if step < 1:
        step = 1
    prev = 0
    while prev < n:
        block_index = min(prev + step, n) - 1
        block_val = str(get_item_value(items[block_index], key)).lower()
        if block_val < query_lower:
            prev -= step                          # MUTANT: prev -= step
        else:
            break
    if prev >= n or prev < 0:
        return -1
    end = min(prev + step, n)
    for i in range(prev, end):
        if str(get_item_value(items[i], key)).lower() == query_lower:
            return i
    return -1


# ════════════════════════════════════════════════════════════════════
# interpolation_search — جهش AOR روی pos + 1
# ════════════════════════════════════════════════════════════════════

def interpolation_search_m01(items, query, key="title"):
    """
    M-AOR-IN-01: left = pos + 1  →  left = pos - 1
    اثر: left به عقب می‌رود → حلقه بی‌نهایت یا -1 اشتباه
    وضعیت: KILLED
    """
    from algorithms.utils import str_rank

    if not query or not items:
        return -1
    query_lower = str(query).lower()
    query_rank = str_rank(query_lower)
    left = 0
    right = len(items) - 1
    while left <= right:
        lo_val = str(get_item_value(items[left], key)).lower()
        hi_val = str(get_item_value(items[right], key)).lower()
        lo_rank = str_rank(lo_val)
        hi_rank = str_rank(hi_val)
        if query_rank < lo_rank or query_rank > hi_rank:
            return -1
        if lo_rank == hi_rank:
            if lo_val == query_lower:
                return left
            return -1
        pos = left + (right - left) * (query_rank - lo_rank) // (hi_rank - lo_rank)
        pos = max(left, min(pos, right))
        mid_val = str(get_item_value(items[pos], key)).lower()
        if mid_val == query_lower:
            return pos + 1                        # MUTANT: + 1
        if str_rank(mid_val) < query_rank:
            left = pos + 1
        else:
            right = pos - 1
    return -1


# ════════════════════════════════════════════════════════════════════
# exponential_search — جهش AOR روی bound // 2
# ════════════════════════════════════════════════════════════════════

def exponential_search_m01(items, query, key="title"):
    """
    M-AOR-ES-01: bound // 2  →  bound // 3
    اثر: left کوچک‌تر از حد لازم → عنصر پیدا نمی‌شود
    وضعیت: KILLED
    """
    if not query or not items:
        return -1
    query_lower = str(query).lower()
    if str(get_item_value(items[0], key)).lower() == query_lower:
        return 0
    n = len(items)
    bound = 1
    while bound < n and str(get_item_value(items[bound], key)).lower() < query_lower:
        bound += 1                                  # MUTANT: += 1 به‌جای *= 2
    left = bound // 2
    right = min(bound - 1, n - 1)               # MUTANT: bound - 1
    while left <= right:
        mid = (left + right) // 2
        mid_val = str(get_item_value(items[mid], key)).lower()
        if mid_val == query_lower:
            return mid
        if mid_val < query_lower:
            left = mid + 1
        else:
            right = mid - 1
    return -1
