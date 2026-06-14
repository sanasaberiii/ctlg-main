"""Manual sorting algorithms for the cognitive test catalog (no built-in sort)."""

from .utils import get_item_value


def _should_swap(a, b, reverse):
    if reverse:
        return a < b
    return a > b


def bubble_sort(items, key="title", reverse=False):
    """Bubble Sort — O(n²) comparison-based sort."""
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            val_a = get_item_value(arr[j], key)
            val_b = get_item_value(arr[j + 1], key)
            if _should_swap(val_a, val_b, reverse):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def insertion_sort(items, key="title", reverse=False):
    """Insertion Sort — build sorted prefix one element at a time."""
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr

    for i in range(1, n):
        current = arr[i]
        val_current = get_item_value(current, key)
        j = i - 1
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


def selection_sort(items, key="title", reverse=False):
    """Selection Sort — repeatedly pick extremum for current position."""
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr

    for i in range(n - 1):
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
        if ext_idx != i:
            arr[i], arr[ext_idx] = arr[ext_idx], arr[i]
    return arr


def _merge(left, right, key, reverse):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        val_left = get_item_value(left[i], key)
        val_right = get_item_value(right[j], key)
        if reverse:
            take_left = val_left >= val_right
        else:
            take_left = val_left <= val_right
        if take_left:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(items, key="title", reverse=False):
    """Merge Sort — divide-and-conquer recursive sort."""
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr

    mid = n // 2
    left = merge_sort(arr[:mid], key=key, reverse=reverse)
    right = merge_sort(arr[mid:], key=key, reverse=reverse)
    return _merge(left, right, key, reverse)


def _partition(arr, low, high, key, reverse):
    pivot = get_item_value(arr[high], key)
    i = low - 1
    for j in range(low, high):
        val_j = get_item_value(arr[j], key)
        if reverse:
            take = val_j >= pivot
        else:
            take = val_j <= pivot
        if take:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort(items, key="title", reverse=False):
    """Quick Sort — partition around pivot recursively."""
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr

    def _quick_sort(low, high):
        if low < high:
            pivot_index = _partition(arr, low, high, key, reverse)
            _quick_sort(low, pivot_index - 1)
            _quick_sort(pivot_index + 1, high)

    _quick_sort(0, n - 1)
    return arr


def _heapify(arr, heap_size, root_index, key, reverse):
    best = root_index
    left = 2 * root_index + 1
    right = 2 * root_index + 2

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
        _heapify(arr, heap_size, best, key, reverse)


def heap_sort(items, key="title", reverse=False):
    """Heap Sort — build heap then extract maximum/minimum repeatedly."""
    arr = list(items)
    n = len(arr)
    if n <= 1:
        return arr

    for i in range(n // 2 - 1, -1, -1):
        _heapify(arr, n, i, key, reverse)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        _heapify(arr, i, 0, key, reverse)
    return arr
