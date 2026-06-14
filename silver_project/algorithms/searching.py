"""Manual search algorithms for the cognitive test catalog."""

from .utils import get_item_value, str_rank


def linear_search(items, query, fields=("title", "description")):
    """
    Linear Search — returns indices of items whose fields contain query.
    Empty query returns all indices.
    """
    if not query:
        return list(range(len(items)))

    query_lower = str(query).lower()
    matches = []
    for i in range(len(items)):
        for field in fields:
            value = str(get_item_value(items[i], field)).lower()
            if query_lower in value:
                matches.append(i)
                break
    return matches


def binary_search(items, query, key="title"):
    """
    Binary Search — exact match on a sorted list by key.
    Returns index or -1 if not found.
    """
    if not query or len(items) == 0:
        return -1

    query_lower = str(query).lower()
    left = 0
    right = len(items) - 1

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


def jump_search(items, query, key="title"):
    """Jump Search — block jump on sorted list, then linear scan in block."""
    if not query or len(items) == 0:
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
            prev += step
        else:
            break

    if prev >= n:
        return -1

    end = min(prev + step, n)
    for i in range(prev, end):
        if str(get_item_value(items[i], key)).lower() == query_lower:
            return i
    return -1


def interpolation_search(items, query, key="title"):
    """Interpolation Search — estimate position on sorted list by key rank."""
    if not query or len(items) == 0:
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
            return pos
        if str_rank(mid_val) < query_rank:
            left = pos + 1
        else:
            right = pos - 1
    return -1


def exponential_search(items, query, key="title"):
    """Exponential Search — exponential bound then binary search on range."""
    if not query or len(items) == 0:
        return -1

    query_lower = str(query).lower()
    if str(get_item_value(items[0], key)).lower() == query_lower:
        return 0

    n = len(items)
    bound = 1
    while bound < n and str(get_item_value(items[bound], key)).lower() < query_lower:
        bound *= 2

    left = bound // 2
    right = min(bound, n - 1)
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


class _TreeNode:
    __slots__ = ("key_val", "index", "left", "right")

    def __init__(self, key_val, index):
        self.key_val = key_val
        self.index = index
        self.left = None
        self.right = None


def _tree_insert(root, key_val, index):
    if root is None:
        return _TreeNode(key_val, index)
    if key_val < root.key_val:
        root.left = _tree_insert(root.left, key_val, index)
    elif key_val > root.key_val:
        root.right = _tree_insert(root.right, key_val, index)
    return root


def tree_search(items, query, key="title"):
    """
    Tree Search (BST) — build binary search tree from sort_field keys,
    then search for exact match. Listed as 'Tree Sort' in search column.
    """
    if not query or len(items) == 0:
        return -1

    query_lower = str(query).lower()
    root = None
    for i in range(len(items)):
        key_val = str(get_item_value(items[i], key)).lower()
        root = _tree_insert(root, key_val, i)

    node = root
    while node is not None:
        if query_lower == node.key_val:
            return node.index
        if query_lower < node.key_val:
            node = node.left
        else:
            node = node.right
    return -1
