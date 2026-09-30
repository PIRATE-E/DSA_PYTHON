# 🥞 Stack Patterns Master Cheat Sheet — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any Stack interview prompt, identify the exact archetype, establish monotonicity or parsing invariants, determine whether indices or values must be stored, and execute the clean $\mathcal{O}(N)$ linear-time implementation from memory.

---

## 🧠 1. Core Mental Paradigm of the Domain

The Stack is governed strictly by **LIFO Recency** (Last-In, First-Out), where insertions and removals occur at the exact same physical boundary.

- **The Pringles Can / Spring-Loaded Cafeteria Tray Metaphor:**
  Imagine potato chips stacked inside a rigid cylindrical can, or clean plates resting on a spring-loaded cafeteria counter. You can only inspect or remove the topmost plate that was placed there most recently. To reach the third plate, you must pop the first two.
- **Algorithmic Recency:**
  The newest arrival holds maximum priority. Used for reversing order, matching symmetrical delimiters, unwinding nested call scopes, and resolving waiting elements whose future boundaries have arrived.
- **Cross-Domain Architectural Contrast:**
  For full architectural contrast against First-In, First-Out (FIFO) Queues, see [`notes/stacks_and_queues_master_guide.md`](../stacks_and_queues_master_guide.md).

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Operation | Formal Name | What It Does | Complexity Target | Python Primitive |
| :--- | :--- | :--- | :--- | :--- |
| **Push** | `push(x)` / `append(x)` | Places new element at the Top of the stack | $\mathcal{O}(1)$ amortized | `stack.append(x)` |
| **Pop** | `pop()` | Removes and returns the element from the Top | $\mathcal{O}(1)$ constant | `stack.pop()` |
| **Peek / Top** | `top()` / `peek()` | Inspects top element without removal | $\mathcal{O}(1)$ constant | `stack[-1]` |
| **Empty Check**| `is_empty()` | Checks if stack contains zero elements | $\mathcal{O}(1)$ constant | `len(stack) == 0` or `not stack` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: Stacks Cognitive Difficulty Progression
========================================================================================
Complexity
   ▲
   │                                                     [Archetype 3]
   │                                                 Monotonic Boundary Spans
   │                                                    (LC #84, LC #42)
   │                                                            ▲
   │                                    [Archetype 2]           │
   │                              Expression Parser & Decoder   │
   │                                  (LC #150, LC #394)        │
   │                                            ▲               │
   │                    [Archetype 4]           │               │
   │               State Invariant Tracking     │               │
   │                  (LC #155, LC #232)        │               │
   │                         ▲                  │               │
   │       [Archetype 1]     │                  │               │
   │     LIFO Reductions     │                  │               │
   │    (LC #20, LC #1047)   │                  │               │
   │             ▲           │                  │               │
   └─────────────┴───────────┴──────────────────┴───────────────┴───────────────────────►
              Phase 1     Phase 2            Phase 3         Phase 4
             (Matching)   (State)           (Parsing)      (Monotonic)
              Gentle      Moderate           Moderate         Steep
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Delimiter Matching & Adjacent Reductions (LC #20, LC #1047):** Foundational LIFO symmetry. Teaches push-on-open and pop-and-match-on-close.
2. **Phase 2: State Invariant Tracking (LC #155, LC #232):** Historical snapshots. Teaches twin auxiliary stacks to maintain $\mathcal{O}(1)$ queryable extrema or invert FIFO order.
3. **Phase 3: Expression Parsing & Decoding (LC #150, LC #394):** Context stashing. Handles multi-level brackets, arithmetic operator precedence, and nested multiplier unfolding.
4. **Phase 4: Monotonic Stack Extrema (LC #739, LC #84, LC #42):** Advanced linear optimization. Eliminates nested $\mathcal{O}(N^2)$ comparisons by maintaining sorted index invariant.

---

## 🧭 4. 30-Second Decision Tree

```text
Title: 30-Second Stack Decision Tree
========================================================================================
[ Problem Prompt Involving Linear Sequences / Strings / Arrays / Waiting Elements ]
│
├── 1. Need NEAREST greater/smaller element, daily temperatures, or boundary spans?
│   └── ➔ Archetype 3: Monotonic Stack
│       ├── Need Next Greater Element? ➔ Monotonic Decreasing Stack (LC #739, #503, #496)
│       └── Need Histogram area or Trapping water? ➔ Monotonic Increasing Stack (LC #84, #42)
│
├── 2. Need SYMMETRICAL delimiter matching or neighbor cancellation?
│   └── ➔ Archetype 1: LIFO Matching & Adjacent Reduction
│       ├── Valid brackets / parenthesis removal? ➔ LC #20, LC #921, LC #1249
│       └── Remove adjacent duplicate letters or clean paths? ➔ LC #1047, LC #71
│
├── 3. Need OPERATOR precedence or nested multi-level bracket decoding?
│   └── ➔ Archetype 2: Parser & Expression Evaluation
│       ├── Postfix / Reverse Polish Notation? ➔ LC #150
│       └── Nested multiplier unfolding `k[string]`? ➔ LC #394
│
└── 4. Need O(1) EXTREMUM query alongside push/pop?
    └── ➔ Archetype 4: State Invariant Tracking
        ├── Constant time minimum query? ➔ LC #155 (Min Stack)
        └── Queue simulation using two stacks? ➔ LC #232 (Queue via Stacks)
========================================================================================
```

---

## ⚡ 5. Archetype Matrix

| Archetype Family | Trigger Keywords | Core Invariant & Mechanics | Sentinel / Guard Needed? | Anchor Problems |
| :--- | :--- | :--- | :--- | :--- |
| **1A: Delimiter Matching** | "Valid parentheses", "balanced brackets", "minimum add" | Open delimiters push; closing delimiter pops and verifies symmetry. | No (`len(stack) == 0` at end) | LC #20, LC #921, LC #1249 |
| **1B: Adjacent Reduction** | "Remove adjacent duplicates", "clean directory path" | Compare incoming item with `stack[-1]`; pop on collision; join at end. | Guard `if stack:` | LC #1047, LC #71 |
| **2A: Expression Parsing** | "Reverse Polish notation", "postfix calculator" | Operands push; operators pop two, compute, and push result. | Guard non-commutative order | LC #150 |
| **2B: Nested Decoding** | "Decode string `k[s]`", "nested multipliers" | Push `(prev_str, k)` context on `[`; pop and unfold multiplier on `]`. | No | LC #394 |
| **3A: Next Greater Element**| "Daily temperatures", "next greater", "warmer day" | **Monotonic Decreasing Index Stack**: Pop smaller elements as larger arrives. | Store **Indices**, not values | LC #739, LC #503, LC #496 |
| **3B: Histogram & Span Area**| "Largest rectangle in histogram", "trapping water" | **Monotonic Increasing Index Stack**: Width derived via $W = R - L - 1$. | **Padded 0-height sentinel** | LC #84, LC #42 |
| **4: State Invariant** | "Min stack in O(1)", "queue using stacks" | Parallel twin stack storing historical minimums at every level. | No | LC #155, LC #232 |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### 1. The Monotonic Stack Taxonomy (The Crown Jewel)
The Monotonic Stack preserves a strictly sorted sequence inside the stack by pruning suboptimal candidates before pushing:

```text
Title: Monotonic Stack Mechanics & Directional Rules
========================================================================================
1. MONOTONIC DECREASING STACK (Finds NEXT GREATER Element):
   - Invariant: Stack elements are strictly decreasing from bottom to top: [9, 7, 5, 2]
   - When a new element X arrives:
     - While stack is NOT empty and X > nums[stack[-1]]:
       - The element on stack[-1] has found its Next Greater Element!
       - Pop it and record X (or current_i) as its answer.
     - Push X onto stack.

2. MONOTONIC INCREASING STACK (Finds NEXT SMALLER Element):
   - Invariant: Stack elements are strictly increasing from bottom to top: [2, 5, 7, 9]
   - When a new element X arrives:
     - While stack is NOT empty and X < nums[stack[-1]]:
       - The element on stack[-1] has found its Next Smaller Element!
       - Pop it and record X as its answer.
     - Push X onto stack.
========================================================================================
```

### 💡 The Golden Rule of Indices vs. Values:
> If the problem asks for **distance, days, span, or area** (e.g., "how many days until warmer weather?", "width of rectangle"), **NEVER store raw values on the stack — ALWAYS store INDICES!** From an index $i$, you can always lookup `nums[i]` in $\mathcal{O}(1)$, but from a raw value, you cannot determine its original position.

### 2. Histogram Width Boundary Invariant (LC #84)
- **The Way:** When popping bar $H = \text{heights}[\text{mid}]$, the current index $i$ serves as the Right Boundary ($R$), and the new stack top serves as the Left Boundary ($L$). The bounding width is $W = R - L - 1$.
- **Equation:**
  $$\text{Area} = \text{heights}[\text{mid}] \times (i - \text{stack}[-1] - 1)$$

### 3. Trapping Rain Water Layer Bounding (LC #42)
- **The Way:** Water is trapped horizontally in layers. When current bar exceeds trough bar, pop trough. Bounding height is constrained by $\min(\text{height}[L], \text{height}[R]) - \text{height}[\text{trough}]$.
- **Equation:**
  $$\text{Trapped Water} = (\min(\text{height}[L], \text{height}[R]) - \text{height}[\text{trough}]) \times (R - L - 1)$$

---

## 🐍 7. Code Templates

### Template 1: Delimiter Matching (LC #20)
```python
def is_valid_parentheses(s: str) -> bool:
    """Validates balanced brackets using LIFO matching."""
    match_map = {')': '(', '}': '{', ']': '['}
    stack = []
    for char in s:
        if char in match_map:
            if not stack or stack[-1] != match_map[char]:
                return False
            stack.pop()
        else:
            stack.append(char)
    return len(stack) == 0
```

### Template 2: Adjacent Reduction (LC #1047)
```python
def remove_adjacent_duplicates(s: str) -> str:
    """Removes all adjacent duplicate characters in-place."""
    stack = []
    for char in s:
        if stack and stack[-1] == char:
            stack.pop()
        else:
            stack.append(char)
    return "".join(stack)
```

### Template 3: Monotonic Decreasing Stack for Next Greater Element (LC #739)
```python
def daily_temperatures(temperatures: list[int]) -> list[int]:
    """Finds waiting days until a warmer temperature using monotonic index stack."""
    n = len(temperatures)
    answer = [0] * n
    stack = []  # Stores indices
    for i, temp in enumerate(temperatures):
        while stack and temp > temperatures[stack[-1]]:
            prev_idx = stack.pop()
            answer[prev_idx] = i - prev_idx
        stack.append(i)
    return answer
```

### Template 4: Monotonic Increasing Stack for Histogram Area (LC #84)
```python
def largest_rectangle_area(heights: list[int]) -> int:
    """Finds maximum rectangular area in histogram using padded sentinels."""
    stack = [-1]
    max_area = 0
    heights.append(0)  # Padded sentinel to flush all remaining bars
    for i, h in enumerate(heights):
        while stack[-1] != -1 and h < heights[stack[-1]]:
            height = heights[stack.pop()]
            width = i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    heights.pop()
    return max_area
```

---

## 🔬 8. Python Memory Reality

```text
Title: Python list Memory Model as a LIFO Stack
========================================================================================
1. Dynamic Array Amortization:
   Python's built-in list is implemented as a contiguous PyObject* dynamic array in C.
   - stack.append(x): O(1) amortized. When capacity is reached, CPython over-allocates
     proportional to ~1.125x to minimize reallocation overhead.
   - stack.pop(): Strictly O(1) from the top (tail). Decrements ob_size without shifting memory.
   - stack[-1]: Direct O(1) pointer dereference at index ob_size - 1.

2. IndexError Defense:
   Attempting stack[-1] or stack.pop() on an empty list raises IndexError immediately.
   Always guard with: while stack and ...

3. collections.deque is Unnecessary for Stacks:
   While deque is required for Queues (O(1) popleft), standard list is actually faster
   and consumes less memory for single-ended LIFO stacks due to CPU cache locality!
========================================================================================
```

---

## ⚠️ 9. Trap Archive

### 1. Monotonic Stack Value vs Index Storage Bug
- **Mistake:** Storing raw temperatures or bar heights on the monotonic stack when index distance is required.
- **Why It Fails:** From a raw value (e.g. `75`), you cannot calculate how many days have elapsed since it was pushed ($i - \text{prev\_idx}$).
- **10-Second Recall Fix:** Follow the Golden Rule: Always push indices `stack.append(i)`. Access values via `temperatures[stack[-1]]`.

### 2. Incomplete Flush at End of Array
- **Mistake:** Forgetting that elements remaining on the stack after the main loop terminates represent open boundaries extending to the end of the array.
- **Why It Fails:** In Largest Rectangle in Histogram, non-decreasing bars remain on the stack without having their areas evaluated.
- **10-Second Recall Fix:** Append a `0`-height sentinel to the end of `heights`, or add an explicit post-processing `while stack:` loop.

### 3. Non-Commutative Operand Order in Expression Parsing
- **Mistake:** In RPN calculator, popping operands and computing `op1 - op2`.
- **Why It Fails:** Because stack pops in LIFO order, the first popped element is the *second* operand ($b$), and the second popped is the *first* operand ($a$). Computing `b - a` reverses division and subtraction!
- **10-Second Recall Fix:** Always unpack: `b = stack.pop(); a = stack.pop(); result = a - b`.

### 4. Residual Delimiters False Positive
- **Mistake:** Returning `True` at the end of a bracket matching function without checking `len(stack) == 0`.
- **Why It Fails:** An input like `"((("` has no unmatched closing brackets, but the stack holds 3 open brackets that were never closed!
- **10-Second Recall Fix:** Always return `len(stack) == 0`.

---

## 📚 10. Domain Problem Library

| # | Problem | LeetCode ID | Workspace Source File | Archetype | 1-Line Mental Model & Key Trap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Valid Parentheses** | LC #20 | [`01_lc20_valid_parentheses.py`](../../code/stacks/stack_matching/01_lc20_valid_parentheses.py) | Archetype 1A: Matching | Push open brackets; match and pop on closing; verify `len == 0`. |
| **02** | **Min Add Make Valid** | LC #921 | [`02_lc921_minimum_add_to_make_parentheses_valid.py`](../../code/stacks/stack_matching/02_lc921_minimum_add_to_make_parentheses_valid.py) | Archetype 1A: Matching | Unmatched surplus vs deficit tracking; count remaining stack elements. |
| **03** | **Min Remove Make Valid** | LC #1249 | [`03_lc1249_minimum_remove_to_make_valid_parentheses.py`](../../code/stacks/stack_matching/03_lc1249_minimum_remove_to_make_valid_parentheses.py) | Archetype 1A: Matching | Index stack stores unmatched indices; set conversion for $\mathcal{O}(1)$ string filtering. |
| **04** | **Remove Adjacent Dups** | LC #1047 | [`04_lc1047_remove_all_adjacent_duplicates_in_string.py`](../../code/stacks/stack_reduction/04_lc1047_remove_all_adjacent_duplicates_in_string.py) | Archetype 1B: Reduction | Compare with `stack[-1]`; pop on collision; join stack characters at end. |
| **05** | **Simplify Path** | LC #71 | [`05_lc71_simplify_path.py`](../../code/stacks/stack_reduction/05_lc71_simplify_path.py) | Archetype 1B: Reduction | Split by `/`; push directory names; pop on `..`; ignore `.` and empty tokens. |
| **06** | **Min Stack** | LC #155 | [`06_lc155_min_stack.py`](../../code/stacks/stack_state_tracking/06_lc155_min_stack.py) | Archetype 4: State Tracking | Twin stack stores cumulative minimums; pop and push in lockstep. |
| **07** | **Queue using Stacks** | LC #232 | [`07_lc232_implement_queue_using_stacks.py`](../../code/stacks/stack_state_tracking/07_lc232_implement_queue_using_stacks.py) | Archetype 4: State Tracking | Dual stack lazy transfer: in_stack for push, out_stack for amortized $\mathcal{O}(1)$ pop. *(Owned by Stack).* |
| **08** | **Evaluate RPN** | LC #150 | [`08_lc150_evaluate_reverse_polish_notation.py`](../../code/stacks/stack_expression_parsing/08_lc150_evaluate_reverse_polish_notation.py) | Archetype 2A: Expression | Operands push; operators pop `b` then `a`; compute `int(a / b)` for zero truncation. |
| **09** | **Decode String** | LC #394 | [`09_lc394_decode_string.py`](../../code/stacks/stack_expression_parsing/09_lc394_decode_string.py) | Archetype 2B: Decoding | Push `(prev_str, k)` on `[`; pop and unfold multiplier on `]`. |
| **10** | **Daily Temperatures** | LC #739 | [`10_lc739_daily_temperatures.py`](../../code/stacks/stack_monotonic/10_lc739_daily_temperatures.py) | Archetype 3A: Monotonic NGE | Monotonic Decreasing Index Stack; pop smaller elements as warmer arrival resolves wait. |
| **11** | **Next Greater Element II**| LC #503 | [`11_lc503_next_greater_element_ii.py`](../../code/stacks/stack_monotonic/11_lc503_next_greater_element_ii.py) | Archetype 3A: Monotonic Circular | Loop $2N$ times with modulo `i % N` to simulate circular array without array duplication. |
| **12** | **Next Greater Element I** | LC #496 | [`12_lc496_next_greater_element_i.py`](../../code/stacks/stack_monotonic/12_lc496_next_greater_element_i.py) | Archetype 3A: Monotonic Subset | Precompute next greater for superset in hash map; map query for subset answers. |
| **13** | **Largest Rectangle** | LC #84 | [`13_lc84_largest_rectangle_in_histogram.py`](../../code/stacks/stack_monotonic/13_lc84_largest_rectangle_in_histogram.py) | Archetype 3B: Monotonic Span | Monotonic Increasing Stack; boundary width $W = R - L - 1$; zero-sentinel flush. |
| **14** | **Trapping Rain Water** | LC #42 | [`14_lc42_trapping_rain_water.py`](../../code/stacks/stack_monotonic/14_lc42_trapping_rain_water.py) | Archetype 3B: Monotonic Water | Horizontal layer trapping: bounded height $\min(L, R) - H_{trough}$; width $R - L - 1$. |

---

## 📎 11. Variation Notes Directory

- 📘 **[Delimiter Matching Notes](delimiter_matching/README.md):** LC #20, #921, #1249 parenthesis balancing and index-stack reconstruction.
- 📗 **[Adjacent Reduction Notes](adjacent_reduction/README.md):** LC #1047, #71 string neighbor annihilation and directory path normalization.
- 📙 **[State Tracking Notes](state_tracking/README.md):** LC #155, #232 auxiliary state tracking and dual-stack FIFO simulation.
- 📕 **[Expression Parsing Notes](expression_parsing/README.md):** LC #150, #394 postfix machine and nested string decoder.
- 📓 **[Monotonic Stack Notes](monotonic_stack/README.md):** LC #739, #503, #496, #84, #42 monotonic decreasing and increasing boundary spans.
