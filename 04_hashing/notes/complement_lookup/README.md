# 🎯 Domain 2: Complement Lookup

> **Domain Objective:** Transform nested quadratic loops $\mathcal{O}(N^2)$ into single-pass streaming lookups $\mathcal{O}(N)$ using the Universal Target Matrix and meet-in-the-middle tuple splitting.

---

## 🧭 Domain Taxonomy & Architecture

This domain optimizes search equations of the form $X + Y = \text{Target}$ and $(A + B) + (C + D) = 0$:

| Variation | Core Focus | Invariant & Mechanism | Anchor Milestone |
| :--- | :--- | :--- | :--- |
| **01: Two Sum Complement** | Linear array pair matching | Single-pass: check `target - x in seen` before `seen[x] = i` | **LC #1 ⏳** |
| **02: Tuple Splitting** | 4-array meet-in-the-middle | Split $4 \to 2+2$: hash sums of $A+B$, query complement $-(c+d)$ | **LC #454 ⏳** |

---

## 📚 Dedicated Variation Notes

- 📘 **[`01_two_sum_complement.md`](01_two_sum_complement.md):** The Universal Target Matrix, single-pass invariant, and self-pairing guards.
- 📗 **[`02_tuple_splitting_meet_in_middle.md`](02_tuple_splitting_meet_in_middle.md):** 4Sum II optimization from $\mathcal{O}(N^4)$ down to $\mathcal{O}(N^2)$.

---

## 🏆 Problem Milestones

| Problem | LeetCode ID | Status | Implementation File |
| :--- | :--- | :--- | :--- |
| **Two Sum** | LC #1 | ⏳ Planned | [`04_hashing/code/complement_lookup/03_lc1_two_sum.py`](../../code/complement_lookup/03_lc1_two_sum.py) |
| **4Sum II** | LC #454 | ⏳ Planned | [`04_hashing/code/complement_lookup/04_lc454_4sum_ii.py`](../../code/complement_lookup/04_lc454_4sum_ii.py) |
