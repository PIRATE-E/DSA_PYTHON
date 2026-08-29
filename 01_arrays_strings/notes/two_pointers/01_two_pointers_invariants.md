# 🎯 Two Pointers — Invariants & Core Archetypes

> **Core Identity:** Traversing a linear array with two pointers moving toward each other (opposite ends), at different speeds (fast/slow writer), or on sorted structures to eliminate nested loops ($O(N^2) \to O(N)$).  
> **Master Anchor Problems:** [`01_two_sum_ii.py`](../../code/array_two_pointers/01_two_sum_ii.py) (LeetCode #167 — Two Sum II), [`02_container_with_most_water.py`](../../code/array_two_pointers/02_container_with_most_water.py) (LeetCode #11 — Container With Most Water), [`03_remove_duplicates.py`](../../code/array_two_pointers/03_remove_duplicates.py) (LeetCode #26 — Remove Duplicates), [`04_merge_sorted_array.py`](../../code/array_two_pointers/04_merge_sorted_array.py) (LeetCode #88 — Merge Sorted Array), [`05_two_sum_unique_pairs.py`](../../code/array_two_pointers/05_two_sum_unique_pairs.py) (Two Sum Unique Pairs), [`06_3sum.py`](../../code/array_two_pointers/06_3sum.py) (LeetCode #15 — 3Sum).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode LeetCode 167 — Two Sum II](https://youtu.be/cQ1Oz4ckcMT)** — Sorted array two pointer convergence.
- 🎥 **[NeetCode LeetCode 11 — Container With Most Water](https://youtu.be/UuiTKBwPgAo)** — Bounding wall height invariant and greedy pointer movement.
- 🎥 **[NeetCode LeetCode 15 — 3Sum](https://youtu.be/jzZsG8n2R9A)** — Fixed element + two-pointer triplet search with complete duplicate skipping.

---

## 🌍 1. Physical Metaphor: The Canyon Squeeze & Bounding Wall

Imagine two hikers walking toward each other from opposite sides of a canyon:
- **Opposite Ends (Sorted Sums):** The path is sorted. If their combined altitude is too low, the bottom hiker walks uphill (`left += 1`). If too high, the top hiker walks downhill (`right -= 1`).
- **Water Container (Bounding Wall):** The amount of water held between two walls is limited by the **shorter wall** ($\text{height} = \min(h_1, h_2)$). Moving the taller wall inward only shrinks the width without any chance of holding more water. Therefore, you **always discard the shorter wall**!

---

## 🎯 2. The 3 Canonical Two-Pointer Archetypes

```text
Title: The 3 Two-Pointer Archetypes

1. Opposite Ends Converging (LC #167, LC #11):
   left = 0, right = N - 1
   Move 'left' rightward or 'right' leftward based on sorted sum or area bounding wall.

2. Fast & Slow In-Place Writer (LC #26, LC #88):
   slow = writer index, fast = reader scan
   Only write and advance 'slow' when nums[fast] is non-duplicate.

3. Fixed Element + Two Pointers (LC #15 3Sum):
   Sort array -> Loop fixed element 'i' -> Two-pointer search on i+1 to N-1 -> Skip duplicates on all 3 pointers!
```

---

## ⚡ 3. Python Code Blueprints

### Opposite Ends: Two Sum II (LeetCode #167)
```python
def twoSum(numbers: list[int], target: int) -> list[int]:
    left, right = 0, len(numbers) - 1
    
    while left < right:
        current_sum = numbers[left] + numbers[right]
        if current_sum == target:
            return [left + 1, right + 1]  # 1-indexed
        elif current_sum < target:
            left += 1
        else:
            right -= 1
            
    return []
```

### In-Place Writer: Remove Duplicates (LeetCode #26)
```python
def removeDuplicates(nums: list[int]) -> int:
    if not nums:
        return 0
        
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
            
    return slow + 1
```

### Fixed Element + Two Pointers: 3Sum (LeetCode #15)
```python
def threeSum(nums: list[int]) -> list[list[int]]:
    nums.sort()
    res = []
    
    for i in range(len(nums) - 2):
        # Skip duplicate fixed elements
        if i > 0 and nums[i] == nums[i - 1]:
            continue
            
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                res.append([nums[i], nums[left], nums[right]])
                # Skip duplicate left and right elements
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1
                right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1
                
    return res
```

---

## ⚠️ 4. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Two-Pointer Practice

1. The 3Sum Duplicate Triplets Trap:
   - Mistake: Only advancing `left += 1` and `right -= 1` after finding a triplet `total == 0`.
   - Why it fails: Produces duplicate output triplets (e.g. `[-1, 0, 1]` repeated multiple times).
   - Correct: Must aggressively skip duplicates on all 3 pointers: the fixed pointer `if i > 0 and nums[i] == nums[i-1]`, and inner pointers `while nums[left] == nums[left+1]` and `while nums[right] == nums[right-1]`.

2. Container With Most Water False Greed:
   - Mistake: Moving the taller wall inward to find a taller height.
   - Why it fails: Width is strictly decreasing. If height is bounded by the shorter wall, moving the taller wall can ONLY decrease or match the area, never increase it. Always move the shorter wall.

3. Merge Sorted Array Overwrite Bug (LC #88):
   - Mistake: Merging from the front ($0 \dots N$).
   - Why it fails: Overwrites unread elements in `nums1`.
   - Correct: Merge from the BACK ($M+N-1 \dots 0$) into the allocated zero-padding slots!
```
