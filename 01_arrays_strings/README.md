# 📦 Topic 1 — Arrays & Strings

> **Master Guide:** [Array Patterns Master Guide & 30s Decision Tree](notes/array_patterns_master_guide.md)  
> **Status:** 🟢 Completed (23 Problems Mastered & Accepted)  
> **Completed Subpackages:** `array_two_pointers/`, `array_sliding_window/`, `string_sliding_window/`, `array_prefix_sum/`

---

## 🎯 Learning Objectives

- [x] Understand static vs dynamic arrays ($O(1)$ amortized append vs $O(N)$ reallocation)
- [x] Master **Two-Pointer Technique** (Opposite ends converging, fast & slow writer, 3Sum)
- [x] Master **Fixed-Size Sliding Window** ($O(1)$ conveyor update math $+nums[high] - nums[high-k]$)
- [x] Master **Variable-Size Sliding Window** (Archetype A Longest, Archetype B Shortest, Multi-Frequency Match, Operation Budget)
- [x] In-place string & array manipulation without extra space
- [x] Master **Prefix Sums & Hash Maps** (Count Type A ✅, Length Type B ✅, Binary Transform ✅, Majority Domination ✅, Modulo Count ✅, Modulo Length Validation ✅, Shortest Removal ✅, 2D Matrix ✅)

---

## 📂 Modular Notes & Code Architecture

```text
01_arrays_strings/
├── code/
│   ├── array_two_pointers/       # 6 Problems (Two Sum II, Container, Duplicates, Merge, Unique Pairs, 3Sum)
│   ├── array_sliding_window/     # 6 Problems (Max Sum K, Max Avg LC643, Threshold LC1343, Cards LC1423, LC209, LC904)
│   ├── string_sliding_window/    # 3 Problems (Unique Substr LC3, Min Window LC76, Replacement LC424)
│   └── array_prefix_sum/         # 8 Problems (LC560, LC325, LC525, LC1124, LC974, LC523, LC1590, LC304)
├── notes/
│   ├── array_patterns_master_guide.md  # 30-Second Interview Decision Tree & Complete Topic 1 Cheat Sheet
│   ├── prefix_sum.md                   # Master Prefix Sum Overview & Universal Target Matrix
│   ├── prefix_sum/                     # Dedicated In-Depth Prefix Sum Domain Notes
│   │   ├── README.md                   # Navigation Index
│   │   ├── 01_target_sum_k.md          # Variation 1: Target Sum K (LC 560, LC 325)
│   │   ├── 02_equilibrium_domination.md# Variation 2: Binary Balance (LC 525) & Domination (LC 1124)
│   │   ├── 03_modulo_arithmetic.md     # Variation 3: Modulo Divisibility (LC 974, LC 523, LC 1590)
│   │   └── 04_matrix_2d.md             # Variation 4: 2D Matrix Inclusion-Exclusion (LC 304)
│   ├── sliding_window/                 # Dedicated Sliding Window Domain Notes
│   │   ├── README.md                   # Navigation Index
│   │   ├── 01_fixed_window.md          # Fixed-Size Window Invariants & Conveyor Math
│   │   ├── 02_variable_window.md       # Variable-Size Window Archetypes (LC 209, LC 904, LC 3, LC 424)
│   │   └── 03_hard_multi_frequency.md  # Hard Multi-Frequency Matching (LC 76)
│   └── two_pointers/                   # Dedicated Two Pointers Domain Notes
│       ├── README.md                   # Navigation Index
│       └── 01_two_pointers_invariants.md # Opposite Ends, In-Place Writer, 3Sum
└── README.md                     # Topic 1 Index & Master Tracking
```

---

## 📚 Complete Solved Problems List (23 Total)

### 1. Array Two Pointers (`code/array_two_pointers/`)
1. [`01_two_sum_ii.py`](code/array_two_pointers/01_two_sum_ii.py) — **LeetCode #167**: Two Sum II (Input Array Is Sorted)
2. [`02_container_with_most_water.py`](code/array_two_pointers/02_container_with_most_water.py) — **LeetCode #11**: Container With Most Water
3. [`03_remove_duplicates.py`](code/array_two_pointers/03_remove_duplicates.py) — **LeetCode #26**: Remove Duplicates from Sorted Array (In-Place Fast/Slow)
4. [`04_merge_sorted_array.py`](code/array_two_pointers/04_merge_sorted_array.py) — **LeetCode #88**: Merge Sorted Array (Reverse In-Place Fill)
5. [`05_two_sum_unique_pairs.py`](code/array_two_pointers/05_two_sum_unique_pairs.py) — Two Sum Unique Pairs (Duplicate Skipping Pointers)
6. [`06_3sum.py`](code/array_two_pointers/06_3sum.py) — **LeetCode #15**: 3Sum (Fixed Element + Two Pointers)

### 2. Array Sliding Window (`code/array_sliding_window/`)
7. [`01_max_sum_subarray_k.py`](code/array_sliding_window/01_max_sum_subarray_k.py) — Max Sum Subarray of Size K (Fixed Window Base)
8. [`02_lc_643_max_avg_subarray.py`](code/array_sliding_window/02_lc_643_max_avg_subarray.py) — **LeetCode #643**: Maximum Average Subarray I
9. [`03_num_subarrays_k_threshold.py`](code/array_sliding_window/03_num_subarrays_k_threshold.py) — **LeetCode #1343**: Number of Sub-arrays of Size K and Avg >= Threshold
10. [`04_lc1423_max_points_from_cards.py`](code/array_sliding_window/04_lc1423_max_points_from_cards.py) — **LeetCode #1423**: Maximum Points You Can Obtain from Cards (Complement Window $N-K$)
11. [`05_lc209_var_sliding_win.py`](code/array_sliding_window/05_lc209_var_sliding_win.py) — **LeetCode #209**: Minimum Size Subarray Sum (Shortest Valid Window)
12. [`06_lc904_fruit_into_baskets.py`](code/array_sliding_window/06_lc904_fruit_into_baskets.py) — **LeetCode #904**: Fruit Into Baskets (At Most $K=2$ Distinct Elements)

### 3. String Sliding Window (`code/string_sliding_window/`)
13. [`01_lc03_longest_substr_no_repeats.py`](code/string_sliding_window/01_lc03_longest_substr_no_repeats.py) — **LeetCode #3**: Longest Substring Without Repeating Characters (Longest Unique Window)
14. [`02_lc76_min_window_substring.py`](code/string_sliding_window/02_lc76_min_window_substring.py) — **LeetCode #76**: Minimum Window Substring (Hard Boss Multi-Frequency Match)
15. [`03_lc424_longest_repeating_character_replacement.py`](code/string_sliding_window/03_lc424_longest_repeating_character_replacement.py) — **LeetCode #424**: Longest Repeating Character Replacement (Operation Budget Invariant)

### 4. Array Prefix Sum (`code/array_prefix_sum/`)
16. [`01_lc560_subarray_sum_equals_k.py`](code/array_prefix_sum/01_lc560_subarray_sum_equals_k.py) — **LeetCode #560**: Subarray Sum Equals K (Type A: Count with `{sum: freq}`, base `{0: 1}`)
17. [`02_lc325_longest_subarray_sum_k.py`](code/array_prefix_sum/02_lc325_longest_subarray_sum_k.py) — **LeetCode #325**: Longest Subarray with Sum Equals K (Type B: Length with `{sum: earliest_idx}`, base `{0: -1}`)
18. [`03_lc525_contiguous_array.py`](code/array_prefix_sum/03_lc525_contiguous_array.py) — **LeetCode #525**: Contiguous Array (Variation 2: Binary Transform $0 \to -1$, base `{0: -1}`)
19. [`04_lc1124_longest_well_performing_interval.py`](code/array_prefix_sum/04_lc1124_longest_well_performing_interval.py) — **LeetCode #1124**: Longest Well-Performing Interval (Variation 2: Majority Domination $\text{sum} > 0$)
20. [`05_lc974_subarray_sums_divisible_by_k.py`](code/array_prefix_sum/05_lc974_subarray_sums_divisible_by_k.py) — **LeetCode #974**: Subarray Sums Divisible by K (Variation 3: Modulo Remainder Count `{rem: freq}`)
21. [`06_lc523_continuous_subarray_sum.py`](code/array_prefix_sum/06_lc523_continuous_subarray_sum.py) — **LeetCode #523**: Continuous Subarray Sum (Variation 3: Modulo Length Validation $\text{len} \ge 2$)
22. [`07_lc1590_make_sum_divisible_by_p.py`](code/array_prefix_sum/07_lc1590_make_sum_divisible_by_p.py) — **LeetCode #1590**: Make Sum Divisible by P (Variation 3: Modulo Shortest Removal `{rem: latest_idx}`)
23. [`08_lc304_range_sum_query_2d.py`](code/array_prefix_sum/08_lc304_range_sum_query_2d.py) — **LeetCode #304**: Range Sum Query 2D - Immutable (Variation 4: 2D Matrix Inclusion-Exclusion $O(1)$ Query)
