# 📊 Domain 3: Frequency Bucketing & Signatures

> **Domain Objective:** Compress unstructured strings and arrays into canonical immutable signatures, enabling $\mathcal{O}(1)$ pattern grouping and linear $\mathcal{O}(N)$ frequency ranking.

---

## 🧭 Domain Taxonomy & Architecture

This domain maps variable-length objects to standardized fingerprints (character counts and frequency buckets):

| Variation | Core Focus | Invariant & Mechanism | Anchor Milestone |
| :--- | :--- | :--- | :--- |
| **01: Frequency Signatures** | Anagram validation & grouping | 26-element integer count tuple `tuple(count)` as dict key | **LC #242 ⏳, LC #49 ⏳** |
| **02: Reverse Bucket Sort** | Linear ranking without sorting | Frequency index array `buckets[freq].append(num)` | **LC #347 ⏳** |

---

## 📚 Dedicated Variation Notes

- 📘 **[`01_character_frequency_signatures.md`](01_character_frequency_signatures.md):** 26-int count tuples, immutable key casting, and anagram grouping.
- 📗 **[`02_reverse_bucket_frequency_sort.md`](02_reverse_bucket_frequency_sort.md):** Inverting frequency to elements in $\mathcal{O}(N)$ time without heaps.

---

## 🏆 Problem Milestones

| Problem | LeetCode ID | Status | Implementation File |
| :--- | :--- | :--- | :--- |
| **Valid Anagram** | LC #242 | ⏳ Planned | [`04_hashing/code/frequency_bucketing/05_lc242_valid_anagram.py`](../../code/frequency_bucketing/05_lc242_valid_anagram.py) |
| **Group Anagrams** | LC #49 | ⏳ Planned | [`04_hashing/code/frequency_bucketing/06_lc49_group_anagrams.py`](../../code/frequency_bucketing/06_lc49_group_anagrams.py) |
| **Top K Frequent Elements**| LC #347 | ⏳ Planned | [`04_hashing/code/frequency_bucketing/07_lc347_top_k_frequent_elements.py`](../../code/frequency_bucketing/07_lc347_top_k_frequent_elements.py) |
