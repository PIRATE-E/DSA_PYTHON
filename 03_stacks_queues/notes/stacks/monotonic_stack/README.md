# 🥞 Monotonic Stack — In-Depth Subpackage Notes

> **Master Patterns Guide:** [`../stack_patterns_master_guide.md`](../stack_patterns_master_guide.md)

---

## 📂 Monotonic Stack Subpackage Index

| # | Variation / Archetype | Key Concept & Invariant | Anchor Problems | Status | Documentation File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Next Greater Element / Temperature Spans** | Monotonic decreasing stack storing indices; resolves waiting elements when a greater value arrives | LC #739 | 🟢 Accepted | [`01_daily_temperatures.md`](01_daily_temperatures.md) |
| **2** | **Circular Array Range Scanning** | Virtual array doubling with modulo indexing ($2N - 1$) over a monotonic stack | LC #503 | 🟢 Accepted | [`02_next_greater_element_ii.md`](02_next_greater_element_ii.md) |
| **3** | **Subset Query Mapping** | Monotonic stack + Hash map precomputing next greater values for subset array lookups | LC #496 | 🟢 Accepted | [`03_next_greater_element_i.md`](03_next_greater_element_i.md) |
| **4** | **Histogram Area & Width Invariants** | Monotonic increasing stack calculating rectangular spans via boundary equation $W = R - L - 1$ | LC #84 | 🟢 Accepted | [`04_largest_rectangle_in_histogram.md`](04_largest_rectangle_in_histogram.md) |
| **5** | **Trough Bounding & Water Trapping** | Monotonic decreasing stack trapping horizontal water slices between boundary walls | LC #42 | 🟢 Accepted | [`05_trapping_rain_water.md`](05_trapping_rain_water.md) |
