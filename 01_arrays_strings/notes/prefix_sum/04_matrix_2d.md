# 🧮 Prefix Sum Variation 4 — 2D Matrix Region Sum (Inclusion-Exclusion)

> **Core Identity:** Querying the sum of elements inside any arbitrary rectangular bounding box $(r1, c1)$ to $(r2, c2)$ in an $R \times C$ grid in $O(1)$ constant time.  
> **Master Anchor Problem:** [`08_lc304_range_sum_query_2d.py`](../../code/array_prefix_sum/08_lc304_range_sum_query_2d.py) (LeetCode #304 — Range Sum Query 2D - Immutable) ✅ **Accepted**.

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode 2D Prefix Sum Guide](https://youtu.be/_KASQfRHOws)** — Visual geometric breakdown of 2D Range Sum Query.
- 🎥 **[In-Depth 2D Prefix Matrix Derivation](https://youtu.be/WibxoqMSMCw)** — Step-by-step inclusion-exclusion proof and padding geometry.

---

## 🎯 1. The 2D Geometry & Inclusion-Exclusion Principle

To calculate the sum of any rectangle from top-left $(r1, c1)$ to bottom-right $(r2, c2)$, we start with the entire area from $(0, 0)$ to $(r2, c2)$, subtract the top and left non-included strips, and add back the top-left corner that was subtracted twice:

```text
Title: 2D Matrix Inclusion-Exclusion Geometry

(0,0) ──────────────┬──────────────┐
  │                 │              │
  │     Area D      │    Area B    │
  │   (Overlap)     │   (Top Strip)│
  │                 │              │
  ├─────────────────(r1, c1)───────┤
  │                 │              │
  │     Area C      │  TARGET AREA │  <-- Desired Sub-matrix
  │  (Left Strip)   │   (r2, c2)   │
  │                 │              │
  └─────────────────┴──────────────┘

Formula:
TargetArea = FullArea - TopStrip - LeftStrip + OverlapCorner
TargetArea = Prefix[r2][c2] - Prefix[r1-1][c2] - Prefix[r2][c1-1] + Prefix[r1-1][c1-1]
```

---

## ⚠️ 2. The Critical Coordinate Padding Shift (Learner Pitfall Archive)

When using an $(R+1) \times (C+1)$ zero-padded table `P` to eliminate edge boundary checks, every 0-indexed coordinate shifts by **`+1`**.

```text
Title: Unpadded vs 1-Based Padded Formula Comparison

Unpadded Formula (Needs complex if/else boundary checks when r1=0 or c1=0):
  Sum = P[r2][c2] - P[r1 - 1][c2] - P[r2][c1 - 1] + P[r1 - 1][c1 - 1]

Padded Formula (Shift every single index by +1):
  Sum = P[r2 + 1][c2 + 1] - P[(r1 - 1) + 1][c2 + 1] - P[r2 + 1][(c1 - 1) + 1] + P[(r1 - 1) + 1][(c1 - 1) + 1]

Algebraic Simplification:
  Sum = P[r2 + 1][c2 + 1] - P[r1][c2 + 1]           - P[r2 + 1][c1]             + P[r1][c1]
```

> **💡 The Coordinate Rule:**
> - Bottom-right `(r2, c2)` maps to `P[r2 + 1][c2 + 1]`
> - Top strip `r1 - 1` maps to `P[r1][c2 + 1]`
> - Left strip `c1 - 1` maps to `P[r2 + 1][c1]`
> - Overlap corner `(r1 - 1, c1 - 1)` maps to `P[r1][c1]`

---

## 🏗️ 3. Full Optimal Python Blueprint ($O(1)$ Query Time)

```python
class NumMatrix:
    def __init__(self, matrix: list[list[int]]):
        if not matrix or not matrix[0]:
            return
        R, C = len(matrix), len(matrix[0])
        # Padded (R+1) x (C+1) grid initialized with 0s
        self.p = [[0] * (C + 1) for _ in range(R + 1)]
        
        # 1. Build 2D Prefix Table ONCE during initialization in O(R * C)
        for r in range(1, R + 1):
            for c in range(1, C + 1):
                self.p[r][c] = (
                    self.p[r - 1][c]         # Top area
                    + self.p[r][c - 1]       # Left area
                    - self.p[r - 1][c - 1]   # Subtract double-counted overlap
                    + matrix[r - 1][c - 1]   # Add current cell value
                )

    def sumRegion(self, r1: int, c1: int, r2: int, c2: int) -> int:
        # 2. Query any arbitrary sub-region in O(1) constant time
        return (
            self.p[r2 + 1][c2 + 1]
            - self.p[r1][c2 + 1]
            - self.p[r2 + 1][c1]
            + self.p[r1][c1]
        )
```
