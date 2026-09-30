# 🥞 State Invariant Tracking — In-Depth Subpackage Notes

> **Master Patterns Guide:** [`../stack_patterns_master_guide.md`](../stack_patterns_master_guide.md)

---

## 📂 State Invariant Tracking Subpackage Index

| # | Variation / Archetype | Key Concept & Invariant | Anchor Problems | Status | Documentation File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Constant-Time Minimum Stack** | Historical state snapshots, sparse twin stack with `<=` guard | LC #155 | 🟢 Accepted | [`01_min_stack.md`](01_min_stack.md) |
| **2** | **Dual-Stack FIFO Simulation** | Amortized $O(1)$ lazy element transfer (`in_stack` to `out_stack`) | LC #232 | 🟢 Accepted | [`02_queue_using_stacks.md`](02_queue_using_stacks.md) |
