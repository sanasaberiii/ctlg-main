"""
sorting_mutants.py — جهش‌های AOR برای sorting.py (فصل 9)

هر تابع یک کپی کامل از تابع اصلی است با دقیقاً یک تغییر حسابی.
خط تغییر یافته با # MUTANT علامت‌گذاری شده است.
"""
# توابع کمکی مستقیماً از ماژول اصلی import می‌شوند — کپی نمی‌شوند
from algorithms.sorting import _should_swap, _merge, _partition, _heapify
from algorithms.utils import get_item_value


# ════════════════════════════════════════════════════════════════════
# bubble_sort — جهش‌های AOR روی محدوده حلقه داخلی:  n - i - 1
# ════════════════════════════════════════════════════════════════════

def bubble_sort_m01(items, key="title", reverse=False):
    """
    M-AOR-BS-01: n - i - 1  →  n + i - 1
    اثر: برای i>=1 محدوده حلقه داخلی از n-1 بزرگ‌تر می‌شود → IndexError
    وضعیت: KILLED (IndexError روی اولین پاس غیراول)
    """
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr
    for i in range(n):
        swapped = False
        for j in range(0, n + i - 1):       # MUTANT: n + i - 1
            val_a = get_item_value(arr[j], key)
            val_b = get_item_value(arr[j + 1], key)
            if _should_swap(val_a, val_b, reverse):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def bubble_sort_m02(items, key="title", reverse=False):
    """
    M-AOR-BS-02: n - i - 1  →  n - i + 1
    اثر: حلقه داخلی در اولین پاس (i=0) تا n بررسی می‌کند → arr[n] → IndexError
    وضعیت: KILLED (IndexError در اولین پاس)
    """
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr
    for i in range(n):
        swapped = False
        for j in range(0, n - i + 1):       # MUTANT: n - i + 1
            val_a = get_item_value(arr[j], key)
            val_b = get_item_value(arr[j + 1], key)
            if _should_swap(val_a, val_b, reverse):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def bubble_sort_m03(items, key="title", reverse=False):
    """
    M-AOR-BS-03: n - i - 1  →  n - i - 2
    اثر: حلقه داخلی یک مقایسه کمتر انجام می‌دهد؛ آخرین جفت هرگز مقایسه نمی‌شود
    برای n=4, i=0: range(0,2) به‌جای range(0,3)
    وضعیت: KILLED (خروجی مرتب نشده برای n>=3)
    """
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 2):       # MUTANT: n - i - 2
            val_a = get_item_value(arr[j], key)
            val_b = get_item_value(arr[j + 1], key)
            if _should_swap(val_a, val_b, reverse):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def bubble_sort_m04(items, key="title", reverse=False):
    """
    M-AOR-BS-04: n - i - 1  →  n * i - 1
    اثر: برای i=0، محدوده range(0, -1) = [] → حلقه داخلی اصلاً اجرا نمی‌شود
          swapped=False → break فوری → لیست بدون مرتب‌سازی برمی‌گردد
    وضعیت: KILLED (هیچ مرتب‌سازی انجام نمی‌شود)
    """
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr
    for i in range(n):
        swapped = False
        for j in range(0, n * i - 1):       # MUTANT: n * i - 1
            val_a = get_item_value(arr[j], key)
            val_b = get_item_value(arr[j + 1], key)
            if _should_swap(val_a, val_b, reverse):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


# ════════════════════════════════════════════════════════════════════
# merge_sort — جهش‌های AOR روی محاسبه mid:  n // 2
# ════════════════════════════════════════════════════════════════════

def merge_sort_m01(items, key="title", reverse=False):
    """
    M-AOR-MS-01: n // 2  →  n // 1  (= n)
    اثر: mid = n → arr[:n] = arr کل → بازگشت نامحدود (RecursionError)
    وضعیت: KILLED (RecursionError برای n>=2)
    """
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr
    mid = n // 1                              # MUTANT: n // 1
    left = merge_sort_m01(arr[:mid], key=key, reverse=reverse)
    right = merge_sort_m01(arr[mid:], key=key, reverse=reverse)
    return _merge(left, right, key, reverse)


def merge_sort_m02(items, key="title", reverse=False):
    """
    M-AOR-MS-02: n // 2  →  n // 3
    اثر: برای n=2، mid=0 → arr[0:] = arr → بازگشت نامحدود (RecursionError)
    وضعیت: KILLED (RecursionError برای n>=2)
    """
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr
    mid = n // 3                              # MUTANT: n // 3
    left = merge_sort_m02(arr[:mid], key=key, reverse=reverse)
    right = merge_sort_m02(arr[mid:], key=key, reverse=reverse)
    return _merge(left, right, key, reverse)


def merge_sort_m03(items, key="title", reverse=False):
    """
    M-AOR-MS-03: n // 2  →  (n + 1) // 2  (تقسیم سقفی به‌جای کفی)
    اثر: تقسیم کمی نامتعادل‌تر است اما هر دو نیمه غیرخالی باقی می‌مانند
          نتیجه نهایی مرتب‌سازی یکسان است.
    وضعیت: EQUIVALENT — خروجی برابر با تابع اصلی برای هر ورودی
    """
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr
    mid = (n + 1) // 2                       # MUTANT: (n + 1) // 2
    left = merge_sort_m03(arr[:mid], key=key, reverse=reverse)
    right = merge_sort_m03(arr[mid:], key=key, reverse=reverse)
    return _merge(left, right, key, reverse)


# ════════════════════════════════════════════════════════════════════
# insertion_sort — جهش AOR روی j = i - 1
# ════════════════════════════════════════════════════════════════════

def insertion_sort_m01(items, key="title", reverse=False):
    """
    M-AOR-IS-01: j = i - 1  →  j = i + 1
    اثر: حلقه while هرگز اجرا نمی‌شود → عنصر جابجا نمی‌شود
    وضعیت: KILLED
    """
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr
    for i in range(1, n):
        current = arr[i]
        val_current = get_item_value(current, key)
        j = i + 1                             # MUTANT: i + 1
        while j >= 0:
            val_j = get_item_value(arr[j], key)
            if reverse:
                if val_j >= val_current:
                    break
            else:
                if val_j <= val_current:
                    break
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = current
    return arr


# ════════════════════════════════════════════════════════════════════
# selection_sort — جهش AOR روی n - 1
# ════════════════════════════════════════════════════════════════════

def selection_sort_m01(items, key="title", reverse=False):
    """
    M-AOR-SS-01: range(n - 1)  →  range(n - 2)
    اثر: آخرین عنصر هرگز در جای درست قرار نمی‌گیرد
    وضعیت: KILLED
    """
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr
    for i in range(n - 2):                    # MUTANT: n - 2
        ext_idx = i
        for j in range(i + 1, n):
            val_j = get_item_value(arr[j], key)
            val_ext = get_item_value(arr[ext_idx], key)
            if reverse:
                if val_j > val_ext:
                    ext_idx = j
            else:
                if val_j < val_ext:
                    ext_idx = j
        if ext_idx == i:                          # MUTANT: == به‌جای !=
            arr[i], arr[ext_idx] = arr[ext_idx], arr[i]
    return arr


# ════════════════════════════════════════════════════════════════════
# quick_sort — جهش AOR روی pivot_index - 1
# ════════════════════════════════════════════════════════════════════

def quick_sort_m01(items, key="title", reverse=False):
    """
    M-AOR-QS-01: i += 1  →  i += 2  در _partition
    اثر: عناصر از partition جا می‌مانند → خروجی نامرتب
    وضعیت: KILLED
    """
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr

    def _partition_mut(low, high):
        pivot = get_item_value(arr[high], key)
        i = low - 1
        for j in range(low, high):
            val_j = get_item_value(arr[j], key)
            if reverse:
                take = val_j >= pivot
            else:
                take = val_j <= pivot
            if take:
                i += 2                              # MUTANT: i += 2
                if i <= high:
                    arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

    def _quick_sort(low, high):
        if low < high:
            pivot_index = _partition_mut(low, high)
            _quick_sort(low, pivot_index - 1)
            _quick_sort(pivot_index + 1, high)

    _quick_sort(0, n - 1)
    return arr


def _heapify_m01(arr, heap_size, root_index, key, reverse):
    """M-AOR-HS-01: 2*root+1 → 2*root+2"""
    best = root_index
    left = 2 * root_index + 2                 # MUTANT: + 2
    right = 2 * root_index + 3                # MUTANT: + 3
    if left < heap_size:
        val_left = get_item_value(arr[left], key)
        val_best = get_item_value(arr[best], key)
        if reverse:
            if val_left < val_best:
                best = left
        else:
            if val_left > val_best:
                best = left
    if right < heap_size:
        val_right = get_item_value(arr[right], key)
        val_best = get_item_value(arr[best], key)
        if reverse:
            if val_right < val_best:
                best = right
        else:
            if val_right > val_best:
                best = right
    if best != root_index:
        arr[root_index], arr[best] = arr[best], arr[root_index]
        _heapify_m01(arr, heap_size, best, key, reverse)


def heap_sort_m01(items, key="title", reverse=False):
    """
    M-AOR-HS-01: 2*root_index+1 → 2*root_index+2 در heapify
    اثر: فرزند چپ/راست اشتباه → heap ناقص → خروجی نامرتب
    وضعیت: KILLED
    """
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr
    for i in range(n // 2 - 1, -1, -1):
        _heapify_m01(arr, n, i, key, reverse)
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        _heapify_m01(arr, i, 0, key, reverse)
    return arr
