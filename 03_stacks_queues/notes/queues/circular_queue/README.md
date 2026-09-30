# 🔄 Circular Queue & Ring Buffers — In-Depth Subpackage Notes

> **Master Guide:** [`../queue_patterns_master_guide.md`](../queue_patterns_master_guide.md)

---

## 📂 Circular Queue Subpackage Index

| # | Variation / Archetype | Key Concept & Invariant | Anchor Problem | Status | Documentation File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Fixed-Size Ring Buffer** | Modulo arithmetic `(tail + 1) % K`; distinguishes full vs empty via `count` tracker | LC #622 (Design Circular Queue) | 🟢 Accepted | [`01_circular_queue_ring_buffer.md`](01_circular_queue_ring_buffer.md) |
| **2** | **Double-Ended Circular Buffer** | Bidirectional modulo pointer wrapping at both Head and Tail | LC #641 (Design Circular Deque) | 🟢 Accepted | [`02_circular_deque_bidirectional_ring.md`](02_circular_deque_bidirectional_ring.md) |
