# 🧮 Prefix Sum & Hash Map — In-Depth Subpackage Notes

> **Top-Level Cheat Sheet:** [`../prefix_sum.md`](../prefix_sum.md)  
> **Master Patterns Guide:** [`../array_patterns_master_guide.md`](../array_patterns_master_guide.md)

---

## 📂 Variation Navigation Index

| # | Variation Name | Key Archetype | Anchor Problems | Documentation File | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Target Sum $K$** | Type A (Count), Type B (Longest) | LC #560, LC #325 | [`01_target_sum_k.md`](01_target_sum_k.md) | 🟢 Complete |
| **2** | **Equilibrium & Domination** | 2-Team (+1/-1) Balance & Strict Dominance | LC #525, LC #1124 | [`02_equilibrium_domination.md`](02_equilibrium_domination.md) | 🟢 Complete |
| **3** | **Modulo Divisibility** | Congruence Matching ($P[j] \% K == P[i-1] \% K$) | LC #974, LC #523, LC #1590 | [`03_modulo_arithmetic.md`](03_modulo_arithmetic.md) | 🟢 Complete |
| **4** | **2D Matrix Inclusion-Exclusion** | 2D Rectangle Grid Region Sum Query | LC #304 | [`04_matrix_2d.md`](04_matrix_2d.md) | 🟢 Complete |

---

## ⚡ Universal Target & Key Matrix

```text
Title: Universal Target Matrix — Why Keys Split or Stay the Same

Problem Type          Target Desired in Slice     Lookup Formula            Storage Key      Key Relationship
─────────────────────────────────────────────────────────────────────────────────────────────────────────────
LC #560 (Sum = K)     Target = K (Non-zero)       current_sum - K           current_sum      TWO KEYS (Different)
LC #325 (Longest K)   Target = K (Non-zero)       current_sum - K           current_sum      TWO KEYS (Different)
LC #525 (Equal 0/1)   Target = 0 (Zero Balance)   current_sum - 0           current_sum      SAME KEY  (Identical)
LC #974 (Count Div)   Target Rem = 0 (Divisible)  current_rem - 0           current_rem      SAME KEY  (Identical)
LC #523 (Valid Div)   Target Rem = 0 (Divisible)  current_rem - 0           current_rem      SAME KEY  (Identical)
LC #1590 (Remove T)   Target Rem = T (Excess)     (current_rem - T) % p     current_rem      TWO KEYS (Different)
```
