"""Shared helpers for algorithm modules."""


def get_item_value(item, key):
    """Extract a comparable value from a dict or model instance."""
    if isinstance(item, dict):
        return item.get(key, "")
    return getattr(item, key, "")


def compare_values(a, b, reverse=False):
    """Return True if a should come before b in sort order."""
    if reverse:
        return a >= b
    return a <= b


def str_rank(value):
    """Numeric rank for interpolation search on string keys."""
    text = str(value).lower()
    if not text:
        return 0
    total = 0
    for ch in text:
        total += ord(ch)
    return total
