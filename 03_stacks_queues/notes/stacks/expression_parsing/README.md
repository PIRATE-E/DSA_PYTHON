# 🥞 Expression Parsing & Evaluation — In-Depth Subpackage Notes

> **Master Patterns Guide:** [`../stack_patterns_master_guide.md`](../stack_patterns_master_guide.md)

---

## 📂 Expression Parsing Subpackage Index

| # | Variation / Archetype | Key Concept & Invariant | Anchor Problems | Status | Documentation File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Postfix / RPN Evaluation** | Postfix evaluation: push operands; pop two operands on operator, compute with zero-truncation, push result | LC #150 | 🟢 Accepted | [`01_evaluate_rpn.md`](01_evaluate_rpn.md) |
| **2** | **Nested Multiplier Decoding** | Nested brackets decoding: push `(prev_str, count)` on `[`; pop and expand on `]` | LC #394 | 🟢 Accepted | [`02_decode_string.md`](02_decode_string.md) |
| **3** | **Infix / Operator Precedence** | Basic calculator: precedence evaluation with sign tracking and bracket recursion | LC #227 | 🔴 Upcoming | — |
