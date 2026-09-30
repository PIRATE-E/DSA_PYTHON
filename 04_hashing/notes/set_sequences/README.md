# 🧩 Domain 4: Set Sequences & Coordinate Boundaries

> **Domain Objective:** Leverage $\mathcal{O}(1)$ set membership testing to detect cycles, extract contiguous sequences without sorting, and deduplicate state spaces.

---

## 🧭 Domain Taxonomy & Architecture

This domain operates on existence verification and streak boundary isolation:

| Variation | Core Focus | Invariant & Mechanism | Anchor Milestone |
| :--- | :--- | :--- | :--- |
| **01: Deduplication** | Instant presence checking | Early return `if x in seen: return True`; or `set(nums)` | **LC #217 ⏳** |
| **02: Longest Consecutive** | Unsorted streak boundaries | Left boundary filter: only walk if `x - 1 not in num_set` | **LC #128 ⏳** |
| **03: State Cycle Detection** | Repeating sequence termination | Visited set: `while n != 1: if n in seen: return False` | **LC #202 ⏳** |

---

## 📚 Dedicated Variation Notes

- 📘 **[`01_membership_deduplication.md`](01_membership_deduplication.md):** Set membership mechanics and early-exit detection.
- 📗 **[`02_longest_consecutive_boundaries.md`](02_longest_consecutive_boundaries.md):** The `x - 1 not in set` left boundary shield for linear $\mathcal{O}(N)$ sequence extraction.
- 📕 **[`03_state_cycle_detection.md`](03_state_cycle_detection.md):** Numerical cycle detection (Happy Number) via visited state memory.

---

## 🏆 Problem Milestones

| Problem | LeetCode ID | Status | Implementation File |
| :--- | :--- | :--- | :--- |
| **Contains Duplicate** | LC #217 | ⏳ Planned | [`04_hashing/code/set_sequences/08_lc217_contains_duplicate.py`](../../code/set_sequences/08_lc217_contains_duplicate.py) |
| **Longest Consecutive Sequence** | LC #128 | ⏳ Planned | [`04_hashing/code/set_sequences/09_lc128_longest_consecutive_sequence.py`](../../code/set_sequences/09_lc128_longest_consecutive_sequence.py) |
| **Happy Number** | LC #202 | ⏳ Planned | [`04_hashing/code/set_sequences/10_lc202_happy_number.py`](../../code/set_sequences/10_lc202_happy_number.py) |
