# 👈👉 Two Pointers Master Cheat Sheet — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any Two Pointers interview prompt, identify the exact archetype, state its invariant and "way", and execute the clean $\mathcal{O}(N)$ implementation from memory.

---

## 🧠 1. Core Mental Paradigm of the Domain

Two Pointers converts an $\mathcal{O}(N^2)$ brute-force search over a linear sequence into a single $\mathcal{O}(N)$ pass by pruning redundant state evaluations.

- **Canyon Bounding-Wall Squeeze (Opposite Ends):**
  Imagine two hikers walking toward each other from opposite ends of a canyon. The width between them continuously narrows. At each step, only the hiker standing at the limiting constraint takes a step inward. Because the array is sorted, every step safely discards an entire row or column of potential pairs without inspection.
- **Writer and Explorer (Same Direction):**
  Imagine a lead explorer inspecting ground ahead while a scribe walks behind building a permanent road. The explorer advances continuously examining every element; the scribe advances and writes only when the explorer discovers unique, valid data.

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Operation | Formal Action | What It Does | Complexity Target | Python Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| **Inward Step** | `low += 1` / `high -= 1` | Squeezes search boundary from limiting side | $\mathcal{O}(1)$ step / $\mathcal{O}(N)$ total | `left += 1` or `right -= 1` |
| **Writer Advance** | `slow += 1; nums[slow] = x` | Overwrites next compact slot with explorer value | $\mathcal{O}(1)$ step / $\mathcal{O}(N)$ total | `nums[slow] = nums[fast]` |
| **Backward Fill** | `nums1[k] = val; k -= 1` | Places largest remaining element from rear | $\mathcal{O}(1)$ step / $\mathcal{O}(M+N)$ total | `nums1[k] = nums2[p2]` |
| **Pivot Scan** | `for i in range(n - 2):` | Fixes one element, delegates remainder to 2-pointer | $\mathcal{O}(N \times N) = \mathcal{O}(N^2)$ | `for i in range(len(nums) - 2):` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: Two Pointers Cognitive Difficulty Progression
========================================================================================
Complexity
   ▲
   │                                                     [Archetype 3]
   │                                              Fixed Pivot + 2 Pointers
   │                                                 (LC #15: 3Sum)
   │                                                        ▲
   │                                                        │
   │                                [Archetype 2]           │
   │                          Same-Direction Compaction     │
   │                             (LC #26, LC #88)           │
   │                                    ▲                   │
   │       [Archetype 1]                │                   │
   │     Opposite-Ends Search           │                   │
   │      (LC #167, LC #11)             │                   │
   │              ▲                     │                   │
   └──────────────┴─────────────────────┴───────────────────┴──────────────────────────►
               Phase 1               Phase 2             Phase 3
             (Sorted Pairs)       (In-Place Writes)    (Pivot Search)
              Gentle Slope            Moderate             Steep
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Opposite-Ends Pair Search (LC #167, LC #11):** Establishes the boundary squeeze invariant. Teaches monotonic movement where `low` and `high` converge strictly inward.
2. **Phase 2: Same-Direction Compaction (LC #26, LC #88):** Introduces asymmetric pointer roles (Fast reader vs Slow writer) and backward filling to prevent memory overwrite collisions.
3. **Phase 3: Fixed Pivot Search (LC #15):** Combines an outer iterative sweep with inner two-pointer convergence, introducing mandatory multi-pointer duplicate pruning loops.

---

## 🧭 4. 30-Second Decision Tree

```text
Title: 30-Second Two Pointers Decision Tree
========================================================================================
[ Problem Prompt Involving Linear Sequences / Pairs / Triplet Search / In-Place Rewrite ]
│
├── 1. Need TARGET SUM or COMPLEMENT PAIR in a SORTED array?
│   └── ➔ Archetype 1A: Opposite-Ends Pair Search
│       ├── Strategy: Start at extremities (0, N - 1); converge inward
│       ├── Action: sum < target -> low += 1; sum > target -> high -= 1
│       └── Anchors: LC #167 (Two Sum II), Amazon OA (Unique Pairs)
│
├── 2. Need BOUNDED AREA or CONTAINER CAPACITY between coordinates?
│   └── ➔ Archetype 1B: Container Bounding Wall Squeeze
│       ├── Strategy: Width shrinks at every step; area bounded by min(h[low], h[high])
│       ├── Action: Always step inward from the shorter wall to seek taller boundary
│       └── Anchor: LC #11 (Container With Most Water)
│
├── 3. Need IN-PLACE DEDUPLICATION or FILTERING without extra memory?
│   └── ➔ Archetype 2A: Same-Direction Fast / Slow Pointer
│       ├── Strategy: Fast scans every item; slow holds write boundary of valid items
│       ├── Action: if nums[fast] != nums[slow]: slow += 1; nums[slow] = nums[fast]
│       └── Anchor: LC #26 (Remove Duplicates from Sorted Array)
│
├── 4. Need MERGING TWO SORTED ARRAYS into one pre-allocated buffer?
│   └── ➔ Archetype 2B: Backward Merge Fill
│       ├── Strategy: Fill from buffer tail (m + n - 1) to head
│       ├── Action: Place max(nums1[p1], nums2[p2]) at tail to protect unread data
│       └── Anchor: LC #88 (Merge Sorted Array)
│
└── 5. Need 3-SUM, 4-SUM, or MULTI-ELEMENT TARGET COMBINATIONS?
    └── ➔ Archetype 3: Fixed Pivot Sweep + Two Pointers
        ├── Strategy: Sort array, iterate pivot i, solve 2-sum on remainder (i + 1, N - 1)
        ├── Action: Skip duplicate pivots AND skip duplicate low/high matches
        └── Anchor: LC #15 (3Sum)
========================================================================================
```

---

## ⚡ 5. Archetype Matrix

| Archetype Family | Trigger Keywords | Core Invariant & Mechanism | Sorted Required? | Anchor Problems |
| :--- | :--- | :--- | :--- | :--- |
| **1A: Opposite-Ends Pair** | "Pair sum in sorted array", "two sum II", "unique pairs" | Inward squeeze: `low` moves right to increase sum, `high` moves left to decrease sum. | **Yes** (Strictly sorted) | LC #167, Amazon OA |
| **1B: Container Squeeze** | "Most water", "contain area", "bounding walls" | Squeeze from shorter wall: Width decreases every step, so area can only increase if height increases. | **No** (Spatial indices) | LC #11 |
| **2A: Fast / Slow Compaction** | "Remove duplicates in-place", "remove target element" | Asymmetric stride: `fast` explores every index; `slow` records valid values at write head. | **Yes** for duplicates | LC #26 |
| **2B: Backward Merge** | "Merge sorted into first array", "large buffer at end" | Reverse filling: Fill target array from index `m + n - 1` backward to protect unread slots. | **Yes** (Both sorted) | LC #88 |
| **3: Fixed Pivot Sweep** | "Three sum", "triplets summing to zero", "four sum" | Sort input, fix pivot index `i`, run opposite-ends squeeze on `(i + 1, n - 1)`. Prune duplicate values. | **Yes** (Sort first) | LC #15 |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### 1A. Opposite-Ends Pair Squeeze
- **The Way:** When current sum is too small, incrementing `low` is the only way to increase sum; when current sum is too large, decrementing `high` is the only way to decrease sum.
- **Update Rule:**
  $$\text{current\_sum} = \text{nums}[low] + \text{nums}[high]$$
  $$\text{if } \text{current\_sum} < \text{target} \implies low \mathrel{+}= 1; \quad \text{elif } \text{current\_sum} > \text{target} \implies high \mathrel{-}= 1$$

### 1B. Container Bounding-Wall Squeeze
- **The Way:** The volume of water trapped between two vertical lines is constrained by the shorter wall. Moving the taller wall inward shrinks the width while keeping the bottleneck height $\le$ the shorter wall, guaranteeing an inferior area. Therefore, always step inward from the shorter wall.
- **Update Rule:**
  $$\text{area} = (high - low) \times \min(\text{height}[low], \text{height}[high])$$
  $$\text{if } \text{height}[low] < \text{height}[high] \implies low \mathrel{+}= 1 \quad \text{else} \implies high \mathrel{-}= 1$$

### 2A. In-Place Writer / Explorer Compaction
- **The Way:** The explorer pointer `fast` checks if the current element differs from the last written unique element at `slow`. If it differs, advance `slow` and write the new value.
- **Update Rule:**
  $$\text{if } \text{nums}[fast] \ne \text{nums}[slow] \implies slow \mathrel{+}= 1; \quad \text{nums}[slow] = \text{nums}[fast]$$

### 2B. Backward Merge Fill
- **The Way:** The buffer in `nums1` has $n$ empty trailing slots. Compare the largest unplaced items from `nums1` and `nums2` and write the larger one to `nums1[write_idx]`, stepping backward.
- **Update Rule:**
  $$\text{if } p2 < 0 \implies \text{break}; \quad \text{if } p1 \ge 0 \text{ and } \text{nums1}[p1] > \text{nums2}[p2] \implies \text{nums1}[k] = \text{nums1}[p1]; p1 \mathrel{-}= 1$$
  $$\text{else} \implies \text{nums1}[k] = \text{nums2}[p2]; p2 \mathrel{-}= 1; \quad k \mathrel{-}= 1$$

### 3. Fixed Pivot Triplet Search
- **The Way:** Fix `nums[i]` as the first element. Search for remainder $-\text{nums}[i]$ using two pointers on `low = i + 1` and `high = n - 1`. Skip all duplicate values on all 3 pointers after matches.
- **Duplicate Pruning Rule:**
  $$\text{if } i > 0 \text{ and } \text{nums}[i] == \text{nums}[i - 1] \implies \text{continue}$$
  $$\text{while } low < high \text{ and } \text{nums}[low] == \text{nums}[low + 1] \implies low \mathrel{+}= 1$$
  $$\text{while } low < high \text{ and } \text{nums}[high] == \text{nums}[high - 1] \implies high \mathrel{-}= 1$$

---

## 🐍 7. Code Templates

### Template 1: Opposite-Ends Pair Search (LC #167, Amazon OA)
```python
def two_pointers_opposite(nums: list[int], target: int) -> list[int]:
    """Finds two elements in sorted array summing to target."""
    low, high = 0, len(nums) - 1
    while low < high:
        current_sum = nums[low] + nums[high]
        if current_sum == target:
            return [low, high]
        elif current_sum < target:
            low += 1
        else:
            high -= 1
    return []
```

### Template 2: Container Bounding Squeeze (LC #11)
```python
def max_area_container(height: list[int]) -> int:
    """Finds maximum water container capacity between wall coordinates."""
    low, high = 0, len(height) - 1
    max_water = 0
    while low < high:
        current_water = (high - low) * min(height[low], height[high])
        max_water = max(max_water, current_water)
        if height[low] < height[high]:
            low += 1
        else:
            high -= 1
    return max_water
```

### Template 3: Same-Direction In-Place Compaction (LC #26)
```python
def remove_duplicates(nums: list[int]) -> int:
    """Deduplicates sorted array in-place, returning count of unique items."""
    if not nums:
        return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1
```

### Template 4: Fixed Pivot Triplet Search (LC #15)
```python
def three_sum(nums: list[int]) -> list[list[int]]:
    """Finds all unique triplets in array that sum to zero."""
    nums.sort()
    result = []
    n = len(nums)
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        if nums[i] > 0:
            break
        low, high = i + 1, n - 1
        while low < high:
            total = nums[i] + nums[low] + nums[high]
            if total == 0:
                result.append([nums[i], nums[low], nums[high]])
                while low < high and nums[low] == nums[low + 1]:
                    low += 1
                while low < high and nums[high] == nums[high - 1]:
                    high -= 1
                low += 1
                high -= 1
            elif total < 0:
                low += 1
            else:
                high -= 1
    return result
```

---

## 🔬 8. Python Memory Reality

```text
Title: Contiguous Array In-Place Pointer Movement in RAM
========================================================================================
Python list in memory: [ PyObject* | PyObject* | PyObject* | PyObject* ]
                           ▲                                ▲
                          low                              high
1. Index dereferencing (nums[low]) is strictly O(1) pointer offset math.
2. In-place mutations (nums[slow] = nums[fast]) overwrite internal 8-byte pointer slots,
   triggering zero memory reallocations and zero garbage collection overhead.
3. Contrast with slicing: nums[low:high] allocates a completely new list copying k pointers!
4. Sorting cost disclaimers: nums.sort() uses Timsort (O(N log N) time, O(N) worst-case space).
========================================================================================
```

---

## ⚠️ 9. Trap Archive

### 1. 3Sum Triplet Duplicate Skipping on All 3 Pointers
- **Mistake:** Skipping duplicates on the outer pivot $i$ but forgetting to skip duplicates on `low` and `high` after recording a match.
- **Why It Fails:** If the array contains duplicate inner pairs (e.g., `[-2, 0, 0, 2, 2]`), matching `[-2, 0, 2]` will immediately match `[-2, 0, 2]` again on the next iteration, producing duplicate triplet outputs.
- **10-Second Recall Fix:** After recording a match, execute twin while loops: `while low < high and nums[low] == nums[low+1]: low += 1`, followed by final single steps `low += 1; high -= 1`.

### 2. Forward Merge Memory Overwrite Collision
- **Mistake:** Merging `nums1` and `nums2` starting from index `0` moving forward.
- **Why It Fails:** Writing `nums2[0]` into `nums1[0]` destroys the existing element at `nums1[0]` before it has been read and compared, corrupting the source array.
- **10-Second Recall Fix:** When merging into a pre-allocated array with trailing space, always fill from back to front ($k = m + n - 1$), writing the largest remaining element first.

### 3. Unsorted Input with Original Index Retention
- **Mistake:** Sorting an unsorted array to apply Two Pointers when the problem requires returning original 0-based indices (e.g., classic LeetCode #1).
- **Why It Fails:** `nums.sort()` scrambles element indices. Recovering original indices requires $\mathcal{O}(N)$ auxiliary memory to store index tuples, losing the $\mathcal{O}(1)$ space advantage over Hash Map.
- **10-Second Recall Fix:** If array is unsorted AND original indices are required, use Hash Map ($\mathcal{O}(N)$ time, $\mathcal{O}(N)$ space). Use Two Pointers only if array is sorted, values-only are needed, or in-place sorting is allowed.

### 4. Taller Wall Shorter Span Fallacy
- **Mistake:** In Container With Most Water (LC #11), moving the taller wall inward when `height[low] > height[high]`.
- **Why It Fails:** Water height is strictly bounded by $\min(h[low], h[high])$. If you move the taller wall inward, the new width is smaller, while the new height is still bounded by the shorter wall. The area is provably strictly smaller.
- **10-Second Recall Fix:** Always advance the pointer pointing to the shorter wall (`if height[low] < height[high]: low += 1 else: high -= 1`).

---

## 📚 10. Domain Problem Library

| # | Problem | LeetCode ID | Workspace Source File | Archetype | 1-Line Mental Model & Key Trap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Two Sum II** | LC #167 | [`01_two_sum_ii.py`](../code/array_two_pointers/01_two_sum_ii.py) | Archetype 1A: Opposite Ends | Sorted array allows $\mathcal{O}(N)$ inward squeeze; watch 1-indexed output shift. |
| **02** | **Container Most Water** | LC #11 | [`02_container_with_most_water.py`](../code/array_two_pointers/02_container_with_most_water.py) | Archetype 1B: Container Squeeze | Area bounded by shorter wall; always advance the shorter wall inward. |
| **03** | **Remove Duplicates** | LC #26 | [`03_remove_duplicates.py`](../code/array_two_pointers/03_remove_duplicates.py) | Archetype 2A: Fast / Slow | In-place writer pointer `slow` advances only when `nums[fast] != nums[slow]`. |
| **04** | **Merge Sorted Array** | LC #88 | [`04_merge_sorted_array.py`](../code/array_two_pointers/04_merge_sorted_array.py) | Archetype 2B: Backward Merge | Fill `nums1` from back to front ($m + n - 1$) to prevent overwriting unread slots. |
| **05** | **Two Sum Unique Pairs** | Amazon OA | [`05_two_sum_unique_pairs.py`](../code/array_two_pointers/05_two_sum_unique_pairs.py) | Archetype 1A: Opposite Ends | Twin duplicate skipping loops (`while nums[i] == nums[i+1]`) after finding a match. |
| **06** | **3Sum** | LC #15 | [`06_3sum.py`](../code/array_two_pointers/06_3sum.py) | Archetype 3: Fixed Pivot Sweep | Sort array, fix pivot $i$, two-pointer squeeze on remainder; skip duplicates on all 3 pointers. |

---

## 📎 11. Variation Notes Directory

- 📘 **[Two Pointers Invariants & Mechanics](two_pointers/01_two_pointers_invariants.md):** Deep-dive conceptual derivation of opposite-ends convergence, fast-slow writer compaction, and formal mathematical proofs of optimality.
