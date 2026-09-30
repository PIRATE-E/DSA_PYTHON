# 🏗️ Domain 1: Hash Table Design & Collision Resolution

> **Domain Objective:** Master the foundational internal mechanics of hash tables from scratch: deterministic hash functions, modulo compression, and collision resolution via separate chaining.

---

## 🧭 Domain Taxonomy & Architecture

This domain deconstructs the black box of dictionaries and sets, implementing the storage engine from raw arrays and linked nodes:

| Variation | Core Focus | Invariant & Mechanism | Anchor Milestone |
| :--- | :--- | :--- | :--- |
| **01: Hash Functions & Modulo** | Arithmetic compression | `idx = (key % cap + cap) % cap`; prime capacity | Foundation |
| **02: Separate Chaining** | Collision handling | Each bucket holds a chain; in-place update or append | **LC #706 🟢 Accepted, LC #705 ⏳** |

---

## 📚 Dedicated Variation Notes

- 📘 **[`01_hash_functions_and_modulo.md`](01_hash_functions_and_modulo.md):** Hash function determinism, avalanche effect, and prime table sizing.
- 📗 **[`02_separate_chaining_collision.md`](02_separate_chaining_collision.md):** Bucket chaining, in-place key overwrite, and safe deletion.

---

## 🏆 Problem Milestones

| Problem | LeetCode ID | Status | Implementation File |
| :--- | :--- | :--- | :--- |
| **Design HashMap** | LC #706 | 🟢 Accepted | [`04_hashing/code/hash_table_design/01_lc706_design_hashmap.py`](../../code/hash_table_design/01_lc706_design_hashmap.py) |
| **Design HashSet** | LC #705 | ⏳ Planned | [`04_hashing/code/hash_table_design/02_lc705_design_hashset.py`](../../code/hash_table_design/02_lc705_design_hashset.py) |
