# گزارش کامل تست نرم‌افزار — پروژه کاتالوگ آزمون ctlg

## 1. سناریو و تکه کد انتخاب‌شده

**سناریو:** فیلتر و مرتب‌سازی کاتالوگ آزمون‌های شناختی (صفحه AvailableTests)

**واحد تحت تست (UUT):** `process_catalog` در `silver_project/algorithms/catalog.py`

**12 الگوریتم پیاده‌سازی‌شده:**

| مرتب‌سازی (6) | جستجو (6) |
|---|---|
| Bubble Sort | Linear Search |
| Insertion Sort | Binary Search |
| Selection Sort | Tree Search (BST) |
| Merge Sort | Jump Search |
| Quick Sort | Interpolation Search |
| Heap Sort | Exponential Search |

---

## 2. مجموعه تست 1 — ACOC (فصل 6)

### 2.1. ISP — پارتیشن‌بندی فضای ورودی

| پارامتر | \|P\| | مقادیر نماینده |
|---|---|---|
| `size` | 3 | `[]`, تک‌عضوی, دوعضوی |
| `order` | 3 | sorted, reverse, random |
| `sort_field` | 3 | title, min_level, time_limit_minutes |
| `sort_algo` | 6 | bubble, insertion, selection, merge, quick, heap |
| `query` | 3 | `""`, `"آزمون"`, `"ناموجود"` |
| `search_algo` | 6 | linear, binary, jump, interpolation, exponential, tree |

### 2.2. فرمول ACOC

```
تعداد = 3 × 3 × 3 × 6 × 3 × 6 = 2916
```

**فایل:** `algorithms/tests/test_coverage.py` → `test_acoc_catalog_combinations`

**Oracle (انتظار خروجی):**
- `total_after == len(items)`
- `total_after <= total_before`
- `total_before == len(items)` ← جهش M-AOR-PC-01 را می‌کشد
- `sort_algorithm` و `search_algorithm` با ورودی برابر

**تست مرتب‌سازی:** `test_acoc_sort_produces_ordered_output` → 6 × 3 = **18** تست

**جمع ACOC: 2916 + 18 = 2934 تست**

---

## 3. مجموعه تست 2 — CFG (فصل 7)

### 3.1. Bubble Sort — CFG

```
[1] شروع → [2] n≤1? →T→ [3] return
              ↓F
         [4] for i → [5] swapped=False → [6] for j
              → [7] swap? →T→ [8] swap / F→ [9] j++
              → [10] not swapped? →T→ [11] break → return
```

| معیار | تست | پوشش |
|---|---|---|
| Node | test_bubble_empty_list | n≤1 |
| Node | test_bubble_already_sorted | حلقه بدون swap |
| Edge | test_bubble_swap_branch_taken | swap=True |
| Edge | test_bubble_swap_branch_not_taken | swap=False |
| Edge | test_bubble_early_exit_no_swaps | break |
| Prime | test_bubble_full_outer_inner_loop | حلقه کامل |

### 3.2. Insertion Sort — CFG

```
[1] n≤1? → [2] for i=1..n → [3] while j≥0 → [4] shift / [5] insert
```

| Node | test_insertion_empty, test_insertion_multiple |
| Edge | test_insertion_shift_branch |
| Prime | test_insertion_full_shift_path |

### 3.3. Selection Sort — CFG

```
[1] for i in 0..n-2 → [2] find min → [3] swap if needed
```

| Node | test_selection_empty, test_selection_multiple |
| Edge | test_selection_swap_branch |
| Prime | test_selection_full_scan_path |

### 3.4. Merge Sort — CFG

```
[1] n≤1? → [2] mid=n//2 → [3] recurse left → [4] recurse right → [5] _merge
```

| Node | test_merge_empty, test_merge_single, test_merge_multiple |
| Edge | test_merge_take_left_branch |
| Prime | test_merge_recursive_divide |

### 3.5. Quick Sort — CFG

```
[1] partition → [2] recurse left → [3] recurse right
```

| Node | test_quick_empty, test_quick_multiple |
| Edge | test_quick_partition_swap_branch |
| Prime | test_quick_recursive_partition_path |

### 3.6. Heap Sort — CFG

```
[1] build heap (i=n//2-1..0) → [2] extract max (i=n-1..1) → heapify
```

| Node | test_heap_empty, test_heap_multiple |
| Edge | test_heap_extract_branch |
| Prime | test_heap_build_and_extract_path |

### 3.7. Linear Search — CFG

```
[1] query empty? → [2] scan items → [3] scan fields → [4] match?
```

| Node | test_linear_empty_query, test_linear_match_found, test_linear_no_match |
| Prime | test_linear_search_multiple_fields |

### 3.8. Binary Search — CFG

```
[1] while left≤right → [2] mid=(l+r)//2 → [3] found? / [4] left=mid+1 / [5] right=mid-1
```

| Node | test_binary_found, test_binary_not_found |
| Edge | test_binary_left/right/mid_branch |
| Prime | test_binary_search_loop_multiple_iterations |

### 3.9. Jump Search — CFG

```
[1] step=√n → [2] jump blocks → [3] linear scan in block
```

| Node | test_jump_found, test_jump_not_found |
| Edge | test_jump_block_advance_branch |
| Prime | test_jump_full_block_scan_path |

### 3.10. Interpolation Search — CFG

```
[1] estimate pos → [2] compare → [3] narrow left/right
```

| Node | test_interpolation_found, test_interpolation_not_found |
| Edge | test_interpolation_left_move_branch |
| Prime | test_interpolation_probe_path |

### 3.11. Exponential Search — CFG

```
[1] bound*=2 → [2] binary search in [bound//2, bound]
```

| Node | test_exponential_found, test_exponential_not_found |
| Edge | test_exponential_bound_branch |
| Prime | test_exponential_full_range_path |

### 3.12. Tree Search (BST) — CFG

```
[1] build BST → [2] traverse left/right → [3] match?
```

| Node | test_tree_found, test_tree_not_found |
| Edge | test_tree_left_branch |
| Prime | test_tree_build_and_search_path |

### 3.13. Catalog Pipeline — CFG

| Node | test_catalog_invalid_algo_defaults |
| Edge | test_catalog_sorted_search_path, test_catalog_linear_search_path |
| Prime | test_catalog_full_pipeline_search_then_sort |
| Prime | test_all_sort_algorithms_prime_path (×6) |
| Prime | test_all_sorted_search_prime_path (×5) |

**جمع CFG: ~75 تست** (Node ~32 + Edge ~18 + Prime ~25)

---

## 4. Mutation Testing — AOR (فصل 9)

### 4.1. جدول جهش‌ها (21 جهش)

| ID | الگوریتم | عبارت اصلی | جهش AOR | وضعیت |
|---|---|---|---|---|
| M-AOR-BS-01 | bubble_sort | n-i-1 | n+i-1 | KILLED |
| M-AOR-BS-02 | bubble_sort | n-i-1 | n-i+1 | KILLED |
| M-AOR-BS-03 | bubble_sort | n-i-1 | n-i-2 | KILLED |
| M-AOR-BS-04 | bubble_sort | n-i-1 | n*i-1 | KILLED |
| M-AOR-IS-01 | insertion_sort | j=i-1 | j=i+1 | KILLED |
| M-AOR-SS-01 | selection_sort | ext_idx!=i | ext_idx==i | KILLED |
| M-AOR-MS-01 | merge_sort | n//2 | n//1 | KILLED |
| M-AOR-MS-02 | merge_sort | n//2 | n//3 | KILLED |
| M-AOR-MS-03 | merge_sort | n//2 | (n+1)//2 | **EQUIVALENT** |
| M-AOR-QS-01 | quick_sort | i+=1 | i+=2 | KILLED |
| M-AOR-HS-01 | heap_sort | 2*i+1 | 2*i+2 | KILLED |
| M-AOR-BN-01 | binary_search | (l+r)//2 | (l-r)//2 | KILLED |
| M-AOR-BN-02 | binary_search | (l+r)//2 | (l+r)*2 | KILLED |
| M-AOR-BN-03 | binary_search | (l+r)//2 | (l+r+1)//2 | **EQUIVALENT** |
| M-AOR-BN-04 | binary_search | left=mid+1 | left=mid-1 | KILLED |
| M-AOR-BN-05 | binary_search | right=mid-1 | right=mid+1 | KILLED |
| M-AOR-JS-01 | jump_search | prev+=step | prev-=step | KILLED |
| M-AOR-IN-01 | interpolation_search | return pos | return pos+1 | KILLED |
| M-AOR-ES-01 | exponential_search | bound*=2 / bound//2 | bound+=1 / bound-1 | KILLED |
| M-AOR-PC-01 | catalog | len(items) | len(items)+1 | KILLED |
| M-AOR-PC-02 | catalog | len(sorted) | len(sorted)-1 | KILLED |

### 4.2. Mutation Score

```
Total Mutants      = 21
Equivalent         = 2  (MS-03, BN-03)
Non-Equivalent     = 19
Killed             = 19
Live               = 0

Mutation Score = 19 / 19 × 100 = 100%
```

**فایل جهش‌ها:** `algorithms/mutants/`  
**فایل تست جهش:** `algorithms/tests/test_mutation_killing.py`

---

## 5. پاسخ سوالات فصل 9

### 5.1. کدام معیار پوشش بهتر بود؟ چرا؟

**Prime Path Coverage** قوی‌ترین معیار بود:

- **Node Coverage** فقط اجرای هر بلوک را تضمین می‌کند، نه درستی خروجی.
- **Edge Coverage** شاخه‌های if/while را پوشش می‌دهد اما مسیرهای ترکیبی طولانی را نه.
- **Prime Path Coverage** مسیرهای ساده (غیرقابل تقسیم) را پوشش می‌دهد؛ مثلاً اجرای کامل حلقه‌های Bubble، بازگشت چندسطحی Merge/Quick، و pipeline کامل catalog. این معیار جهش‌های ظریف مثل M-AOR-BS-03 (یک مقایسه کمتر) را شناسایی می‌کند.

### 5.2. کدام تست‌ها شکست خوردند؟

روی **کد اصلی:** هیچ تستی شکست نمی‌خورد — **3034 passed**.

هنگام **اجرای جهش‌ها** (mutant):

| جهش | تست‌های کُشنده |
|---|---|
| M-AOR-BS-01/02 | هر تست bubble با n≥2 → IndexError |
| M-AOR-BS-03/04 | test_bubble_full_outer_inner_loop, test_acoc_sort |
| M-AOR-IS-01 | IndexError در insertion |
| M-AOR-SS-01 | test_selection_full_scan_path |
| M-AOR-MS-01/02 | RecursionError در merge |
| M-AOR-QS-01 | test_quick_recursive_partition_path |
| M-AOR-HS-01 | test_heap_build_and_extract_path |
| M-AOR-BN-01..05 | test_binary_* |
| M-AOR-JS-01 | test_jump_block_advance_branch |
| M-AOR-IN-01 | test_interpolation_probe_path |
| M-AOR-ES-01 | test_exponential_full_range_path |
| M-AOR-PC-01/02 | test_acoc_catalog_combinations |

### 5.3. چگونه Mutation Score بهبود یافت؟

1. اضافه کردن `assert total_before == len(items)` در ACOC → کشته شدن M-AOR-PC-01
2. گسترش جهش‌ها به **همه 12 الگوریتم**
3. نوشتن `test_mutation_killing.py` با تست هدفمند برای هر جهش
4. **نتیجه نهایی: 100%**

---

## 6. جمع کل تست‌ها

| لایه | معیار | تعداد |
|---|---|---|
| ACOC | All Combinations | 2916 |
| ACOC | Sort oracle | 18 |
| ACOC | Count verification | 1 |
| CFG | Node Coverage | ~32 |
| CFG | Edge Coverage | ~18 |
| CFG | Prime Path Coverage | ~25 |
| Mutation | Per-mutant tests | 25 |
| **جمع** | | **3034** |

---

## 7. اجرا

```powershell
cd silver_project
python -m pytest algorithms/tests/ -v
python -m pytest algorithms/tests/test_coverage.py -k "acoc" -v
python -m pytest algorithms/tests/test_mutation_killing.py -v
```

**نتیجه:** `3034 passed`
