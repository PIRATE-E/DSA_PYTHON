# 🗄️ Queue Fundamentals — In-Depth Subpackage Notes

> **Master Guide:** [`../queue_patterns_master_guide.md`](../queue_patterns_master_guide.md)

---

## 📂 Queue Fundamentals Subpackage Index

| # | Variation / Topic | Key Concept & Invariant | Anchor Implementation | Status | Documentation File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **CPython Deque Internals & FIFO Mechanics** | Why `list.pop(0)` is an $\mathcal{O}(N)$ disaster; doubly-linked 64-item block list in CPython | Custom Linked Queue vs `collections.deque` | 🟡 In Progress | [`01_queue_anatomy_and_python_deque.md`](01_queue_anatomy_and_python_deque.md) |
| **2** | **Sliding Time-Window Stream Buffering** | Expiring timestamps outside active delta window ($t - 3000$) via FIFO queue | LC #933 (Number of Recent Calls) | 🟢 Accepted | [`02_sliding_window_stream_recent_calls.md`](02_sliding_window_stream_recent_calls.md) |
| **3** | **Simulating LIFO with FIFO Primitives** | Queue rotation and dual-queue inversion protocols | LC #225 (Implement Stack using Queues) | 🟢 Accepted | [`03_implement_stack_using_queues.md`](03_implement_stack_using_queues.md) |
