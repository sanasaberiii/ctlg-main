import pytest

from algorithms.sorting import (
    bubble_sort,
    insertion_sort,
    selection_sort,
    merge_sort,
    quick_sort,
    heap_sort,
)
from algorithms.searching import (
    linear_search,
    binary_search,
    jump_search,
    interpolation_search,
    exponential_search,
    tree_search,
)
from algorithms.catalog import process_catalog, get_item_value


# --- fixtures ---

@pytest.fixture
def sample_items():
    return [
        {"title": "آزمون حافظه", "min_level": 10, "time_limit_minutes": 30, "description": "تست حافظه"},
        {"title": "آزمون تمرکز", "min_level": 5, "time_limit_minutes": 20, "description": "تست تمرکز"},
        {"title": "آزمون منطق", "min_level": 15, "time_limit_minutes": 45, "description": "تست منطق"},
        {"title": "تعیین سطح", "min_level": 1, "time_limit_minutes": 60, "description": "placement"},
    ]


@pytest.fixture
def sorted_titles():
    return [{"title": chr(c)} for c in range(ord("a"), ord("z") + 1)]


# --- ISP partitions (Chapter 6) ---

SIZE_VALUES = [[], [{"title": "a", "min_level": 1}], [{"title": "b", "min_level": 2}, {"title": "a", "min_level": 1}]]
ORDER_VALUES = ["sorted", "reverse", "random"]
SORT_FIELD_VALUES = ["title", "min_level", "time_limit_minutes"]
SORT_ALGO_VALUES = ["bubble", "insertion", "selection", "merge", "quick", "heap"]
QUERY_VALUES = ["", "آزمون", "ناموجود"]
SEARCH_ALGO_VALUES = ["linear", "binary", "jump", "interpolation", "exponential", "tree"]

# ACOC count: 3 × 3 × 3 × 6 × 3 × 6 = 2916
ACOC_COMBINATION_COUNT = (
    len(SIZE_VALUES)
    * len(ORDER_VALUES)
    * len(SORT_FIELD_VALUES)
    * len(SORT_ALGO_VALUES)
    * len(QUERY_VALUES)
    * len(SEARCH_ALGO_VALUES)
)


def _ordered_items(order, base=None):
    base = base or [
        {"title": "c", "min_level": 3, "time_limit_minutes": 30, "description": ""},
        {"title": "a", "min_level": 1, "time_limit_minutes": 10, "description": ""},
        {"title": "b", "min_level": 2, "time_limit_minutes": 20, "description": ""},
    ]
    if order == "sorted":
        return sorted(base, key=lambda x: x["title"])
    if order == "reverse":
        return sorted(base, key=lambda x: x["title"], reverse=True)
    return base


def _assert_sorted(items, sort_field, reverse=False):
    for i in range(len(items) - 1):
        a = get_item_value(items[i], sort_field)
        b = get_item_value(items[i + 1], sort_field)
        if reverse:
            assert a >= b
        else:
            assert a <= b


# --- ACOC: All Combinations (Chapter 6) ---

@pytest.mark.parametrize("size", SIZE_VALUES)
@pytest.mark.parametrize("order", ORDER_VALUES)
@pytest.mark.parametrize("sort_field", SORT_FIELD_VALUES)
@pytest.mark.parametrize("sort_algo", SORT_ALGO_VALUES)
@pytest.mark.parametrize("query", QUERY_VALUES)
@pytest.mark.parametrize("search_algo", SEARCH_ALGO_VALUES)
def test_acoc_catalog_combinations(size, order, sort_field, sort_algo, query, search_algo):
    """ACOC — all parameter combinations for catalog processing."""
    if size == []:
        items = []
    elif len(size) <= 2:
        items = list(size)
    else:
        items = _ordered_items(order)

    result = process_catalog(
        items,
        query=query,
        sort_algo=sort_algo,
        search_algo=search_algo,
        sort_field=sort_field,
        reverse=False,
    )
    assert "items" in result
    assert "meta" in result
    assert result["meta"]["total_after"] == len(result["items"])
    assert result["meta"]["total_after"] <= result["meta"]["total_before"]
    assert result["meta"]["total_before"] == len(items)
    assert result["meta"]["sort_algorithm"] == sort_algo
    assert result["meta"]["search_algorithm"] == search_algo


@pytest.mark.parametrize("sort_algo", SORT_ALGO_VALUES)
@pytest.mark.parametrize("sort_field", SORT_FIELD_VALUES)
def test_acoc_sort_produces_ordered_output(sort_algo, sort_field, sample_items):
    """ACOC oracle — output must be sorted by selected field (6 × 3 = 18 tests)."""
    result = process_catalog(sample_items, sort_algo=sort_algo, sort_field=sort_field)
    _assert_sorted(result["items"], sort_field)


def test_acoc_combination_count_is_2916():
    """3 × 3 × 3 × 6 × 3 × 6 = 2916 combinations."""
    assert ACOC_COMBINATION_COUNT == 2916


# --- CFG: Node Coverage (Chapter 7) ---

class TestNodeCoverage:
    """One test per major CFG node in each algorithm."""

    # Bubble Sort
    def test_bubble_empty_list(self):
        assert bubble_sort([]) == []

    def test_bubble_single_element(self):
        assert bubble_sort([{"title": "x"}]) == [{"title": "x"}]

    def test_bubble_already_sorted(self):
        items = [{"title": "a"}, {"title": "b"}, {"title": "c"}]
        assert bubble_sort(items, key="title") == items

    def test_bubble_reverse_sorted(self):
        items = [{"title": "c"}, {"title": "b"}, {"title": "a"}]
        assert bubble_sort(items, key="title")[0]["title"] == "a"

    # Insertion Sort
    def test_insertion_empty(self):
        assert insertion_sort([]) == []

    def test_insertion_single(self):
        assert insertion_sort([{"title": "z"}]) == [{"title": "z"}]

    def test_insertion_multiple(self):
        items = [{"title": "c"}, {"title": "a"}, {"title": "b"}]
        assert [x["title"] for x in insertion_sort(items, key="title")] == ["a", "b", "c"]

    # Selection Sort
    def test_selection_empty(self):
        assert selection_sort([]) == []

    def test_selection_multiple(self):
        items = [{"title": "c"}, {"title": "a"}, {"title": "b"}]
        assert [x["title"] for x in selection_sort(items, key="title")] == ["a", "b", "c"]

    # Merge Sort
    def test_merge_empty(self):
        assert merge_sort([]) == []

    def test_merge_single(self):
        assert merge_sort([{"title": "z"}]) == [{"title": "z"}]

    def test_merge_multiple(self):
        items = [{"title": "c"}, {"title": "a"}, {"title": "b"}]
        assert [x["title"] for x in merge_sort(items, key="title")] == ["a", "b", "c"]

    # Quick Sort
    def test_quick_empty(self):
        assert quick_sort([]) == []

    def test_quick_multiple(self):
        items = [{"title": "c"}, {"title": "a"}, {"title": "b"}]
        assert [x["title"] for x in quick_sort(items, key="title")] == ["a", "b", "c"]

    # Heap Sort
    def test_heap_empty(self):
        assert heap_sort([]) == []

    def test_heap_multiple(self):
        items = [{"title": "c"}, {"title": "a"}, {"title": "b"}]
        assert [x["title"] for x in heap_sort(items, key="title")] == ["a", "b", "c"]

    # Linear Search
    def test_linear_empty_query(self, sample_items):
        assert linear_search(sample_items, "") == list(range(len(sample_items)))

    def test_linear_match_found(self, sample_items):
        assert len(linear_search(sample_items, "حافظه")) >= 1

    def test_linear_no_match(self, sample_items):
        assert linear_search(sample_items, "xyz_not_found") == []

    # Binary Search
    def test_binary_found(self):
        items = [{"title": "a"}, {"title": "b"}, {"title": "c"}]
        assert binary_search(items, "b", key="title") == 1

    def test_binary_not_found(self):
        items = [{"title": "a"}, {"title": "c"}]
        assert binary_search(items, "b", key="title") == -1

    def test_binary_empty_query(self, sample_items):
        assert binary_search(sample_items, "") == -1

    # Jump Search
    def test_jump_found(self):
        items = [{"title": "a"}, {"title": "b"}, {"title": "c"}, {"title": "d"}]
        assert jump_search(items, "c", key="title") == 2

    def test_jump_not_found(self):
        items = [{"title": "a"}, {"title": "b"}, {"title": "c"}]
        assert jump_search(items, "z", key="title") == -1

    def test_jump_empty_query(self):
        assert jump_search([{"title": "a"}], "") == -1

    # Interpolation Search
    def test_interpolation_found(self):
        items = [{"title": "a"}, {"title": "b"}, {"title": "c"}, {"title": "d"}]
        assert interpolation_search(items, "c", key="title") == 2

    def test_interpolation_not_found(self):
        items = [{"title": "a"}, {"title": "b"}, {"title": "d"}]
        assert interpolation_search(items, "c", key="title") == -1

    # Exponential Search
    def test_exponential_found(self, sorted_titles):
        assert exponential_search(sorted_titles, "m", key="title") == ord("m") - ord("a")

    def test_exponential_not_found(self, sorted_titles):
        assert exponential_search(sorted_titles, "zzz", key="title") == -1

    # Tree Search
    def test_tree_found(self):
        items = [{"title": "b"}, {"title": "a"}, {"title": "c"}]
        assert tree_search(items, "b", key="title") == 0

    def test_tree_not_found(self):
        items = [{"title": "a"}, {"title": "b"}]
        assert tree_search(items, "c", key="title") == -1

    # Catalog defaults
    def test_catalog_invalid_algo_defaults(self, sample_items):
        result = process_catalog(sample_items, sort_algo="invalid", search_algo="invalid")
        assert result["meta"]["sort_algorithm"] == "bubble"
        assert result["meta"]["search_algorithm"] == "linear"


class TestEdgeCoverage:
    """One test per decision edge (branch transition)."""

    def test_bubble_swap_branch_taken(self):
        items = [{"title": "b"}, {"title": "a"}]
        assert bubble_sort(items, key="title")[0]["title"] == "a"

    def test_bubble_swap_branch_not_taken(self):
        items = [{"title": "a"}, {"title": "b"}]
        assert bubble_sort(items, key="title") == items

    def test_bubble_early_exit_no_swaps(self):
        items = [{"title": "a"}, {"title": "b"}, {"title": "c"}]
        assert bubble_sort(items, key="title") == items

    def test_bubble_reverse_true_branch(self):
        items = [{"title": "a"}, {"title": "c"}, {"title": "b"}]
        assert bubble_sort(items, key="title", reverse=True)[0]["title"] == "c"

    def test_insertion_shift_branch(self):
        items = [{"title": "b"}, {"title": "a"}]
        assert insertion_sort(items, key="title")[0]["title"] == "a"

    def test_selection_swap_branch(self):
        items = [{"title": "c"}, {"title": "a"}, {"title": "b"}]
        assert selection_sort(items, key="title")[0]["title"] == "a"

    def test_merge_take_left_branch(self):
        left = [{"title": "a"}]
        right = [{"title": "b"}]
        from algorithms.sorting import _merge
        assert [x["title"] for x in _merge(left, right, "title", False)] == ["a", "b"]

    def test_quick_partition_swap_branch(self):
        items = [{"title": "c"}, {"title": "a"}, {"title": "b"}]
        assert quick_sort(items, key="title")[0]["title"] == "a"

    def test_heap_extract_branch(self):
        items = [{"title": "c"}, {"title": "a"}, {"title": "b"}]
        assert heap_sort(items, key="title")[0]["title"] == "a"

    def test_binary_left_branch(self):
        items = [{"title": "a"}, {"title": "c"}, {"title": "e"}]
        assert binary_search(items, "a", key="title") == 0

    def test_binary_right_branch(self):
        items = [{"title": "a"}, {"title": "c"}, {"title": "e"}]
        assert binary_search(items, "e", key="title") == 2

    def test_binary_mid_branch(self):
        items = [{"title": "a"}, {"title": "c"}, {"title": "e"}]
        assert binary_search(items, "c", key="title") == 1

    def test_jump_block_advance_branch(self):
        items = [{"title": chr(c)} for c in range(ord("a"), ord("k") + 1)]
        assert jump_search(items, "j", key="title") == 9

    def test_interpolation_left_move_branch(self):
        items = [{"title": "a"}, {"title": "b"}, {"title": "c"}, {"title": "d"}, {"title": "e"}]
        assert interpolation_search(items, "a", key="title") == 0

    def test_exponential_bound_branch(self, sorted_titles):
        assert exponential_search(sorted_titles, "y", key="title") == ord("y") - ord("a")

    def test_tree_left_branch(self):
        items = [{"title": "c"}, {"title": "a"}, {"title": "b"}]
        assert tree_search(items, "a", key="title") == 1

    def test_catalog_sorted_search_path(self, sample_items):
        result = process_catalog(sample_items, query="آزمون منطق", search_algo="binary", sort_field="title")
        assert result["meta"]["search_algorithm"] == "binary"

    def test_catalog_linear_search_path(self, sample_items):
        result = process_catalog(sample_items, query="آزمون", search_algo="linear")
        assert result["meta"]["total_after"] >= 1


class TestPrimePathCoverage:
    """Prime paths through loops, recursion, and full pipeline."""

    def test_bubble_full_outer_inner_loop(self):
        items = [{"title": "d"}, {"title": "c"}, {"title": "b"}, {"title": "a"}]
        assert [x["title"] for x in bubble_sort(items, key="title")] == ["a", "b", "c", "d"]

    def test_insertion_full_shift_path(self):
        items = [{"title": "d"}, {"title": "c"}, {"title": "b"}, {"title": "a"}]
        assert [x["title"] for x in insertion_sort(items, key="title")] == ["a", "b", "c", "d"]

    def test_selection_full_scan_path(self):
        items = [{"title": "d"}, {"title": "c"}, {"title": "b"}, {"title": "a"}]
        assert [x["title"] for x in selection_sort(items, key="title")] == ["a", "b", "c", "d"]

    def test_merge_recursive_divide(self):
        items = [{"title": f"t{i}"} for i in [5, 3, 1, 4, 2]]
        result = merge_sort(items, key="title")
        assert [x["title"] for x in result] == sorted([x["title"] for x in items])

    def test_quick_recursive_partition_path(self):
        items = [{"title": f"t{i}"} for i in [5, 3, 1, 4, 2]]
        result = quick_sort(items, key="title")
        assert [x["title"] for x in result] == sorted([x["title"] for x in items])

    def test_heap_build_and_extract_path(self):
        items = [{"title": f"t{i}"} for i in [5, 3, 1, 4, 2]]
        result = heap_sort(items, key="title")
        assert [x["title"] for x in result] == sorted([x["title"] for x in items])

    def test_binary_search_loop_multiple_iterations(self, sorted_titles):
        idx = binary_search(sorted_titles, "m", key="title")
        assert idx == ord("m") - ord("a")

    def test_jump_full_block_scan_path(self, sorted_titles):
        assert jump_search(sorted_titles, "m", key="title") == ord("m") - ord("a")

    def test_interpolation_probe_path(self, sorted_titles):
        assert interpolation_search(sorted_titles, "m", key="title") == ord("m") - ord("a")

    def test_exponential_full_range_path(self, sorted_titles):
        assert exponential_search(sorted_titles, "m", key="title") == ord("m") - ord("a")

    def test_tree_build_and_search_path(self):
        items = [{"title": f"t{i}"} for i in [5, 3, 1, 4, 2]]
        assert tree_search(items, "t3", key="title") == 1

    def test_catalog_full_pipeline_search_then_sort(self, sample_items):
        result = process_catalog(
            sample_items,
            query="آزمون",
            sort_algo="merge",
            search_algo="linear",
            sort_field="min_level",
            reverse=True,
        )
        _assert_sorted(result["items"], "min_level", reverse=True)

    def test_linear_search_multiple_fields(self):
        items = [{"title": "x", "description": "حافظه"}, {"title": "y", "description": "other"}]
        assert linear_search(items, "حافظه") == [0]

    @pytest.mark.parametrize("sort_algo", SORT_ALGO_VALUES)
    def test_all_sort_algorithms_prime_path(self, sort_algo):
        items = [{"title": "d"}, {"title": "b"}, {"title": "c"}, {"title": "a"}]
        result = process_catalog(items, sort_algo=sort_algo, sort_field="title")
        _assert_sorted(result["items"], "title")

    @pytest.mark.parametrize("search_algo", ["binary", "jump", "interpolation", "exponential", "tree"])
    def test_all_sorted_search_prime_path(self, search_algo):
        items = [{"title": "a"}, {"title": "b"}, {"title": "c"}, {"title": "d"}]
        result = process_catalog(items, query="c", search_algo=search_algo, sort_field="title")
        assert result["meta"]["total_after"] == 1
        assert get_item_value(result["items"][0], "title") == "c"
