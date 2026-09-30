# 🧮 Set Sequences Master Cheat Sheet — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any Consecutive Range, Deduplication, or Cycle Detection prompt, identify the set membership invariant, state the streak start filter (`x - 1 not in set`), and execute the optimal $\mathcal{O}(N)$ implementation from memory.

---

## 🧠 1. Core Mental Paradigm of the Domain

Hash Sets provide instantaneous $\mathcal{O}(1)$ membership testing (`x in num_set`), enabling the extraction of continuous mathematical sequences and cycle detection without sorting the input array:

- **The VIP Guest List at the Door (Deduplication):**
  Imagine a bouncer standing at an event entrance with a digital clipboard. As each person arrives, the bouncer taps their name into the system. If the name is already on the checked-in list (**`x in seen`**), entry is denied (**Duplicate Detected**).
- **The Chain Link Isolator (Longest Consecutive Sequence):**
  Imagine a box of scattered metal chain links labeled with numbers ($[100, 4, 200, 1, 3, 2]$). To find the longest continuous chain without sorting them, you dump all links onto a magnetic board (**`set`**). You look at link `4`. Can it be the start of a chain? No, because link `3` exists on the board! You look at link `1`. Does link `0` exist? No! Therefore, link `1` is a **True Chain Head**. You walk forward: $1 \to 2 \to 3 \to 4$, measuring length $4$. By **only initiating walks from true heads**, each link is visited at most twice, guaranteeing strict **$\mathcal{O}(N)$ runtime**!

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Operation | Formal Name | What It Does | Complexity Target | Python Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| **Set Ingestion** | `build_set(nums)` | Converts array to hash set | $\mathcal{O}(N)$ time & space | `num_set = set(nums)` |
| **Membership Probe**| `contains(s, x)` | Tests existence in table | $\mathcal{O}(1)$ avg | `if x in num_set:` |
| **Streak Walk** | `walk(head)` | Steps $x + 1$ until absent | $\mathcal{O}(L)$ time | `while curr + 1 in num_set:` |
| **Digit Sum Step** | `next_happy(n)` | Computes sum of squared digits| $\mathcal{O}(\log_{10} N)$ time | `sum(int(d)**2 for d in str(n))` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: Set Sequences Archetype Progression Curve
========================================================================================
Complexity
   ▲
   │                                              [Archetype 3: Longest Consecutive]
   │                                            Intelligent Streak Start Filtering
   │                                                           (LC #128 ⏳)
   │                                                              ▲
   │                                [Archetype 2: Cycle Detection]│
   │                                Visited State Memory          │
   │                                       (LC #202 ⏳)           │
   │                                            ▲                 │
   │       [Archetype 1: Deduplication]         │                 │
   │       O(1) Membership Guard                │                 │
   │                     (LC #217 ⏳)           │                 │
   │                          ▲                 │                 │
   └──────────────────────────┴─────────────────┴─────────────────┴─────────────────────►
                            Phase 1           Phase 2           Phase 3
                          Gentle Slope        Moderate           Steep
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Deduplication (LC #217 ⏳):** Basic set existence testing. Contrasts `len(nums) == len(set(nums))` against early-exit single-pass set insertions.
2. **Phase 2: Cycle Detection (LC #202 ⏳):** State space tracking. Records intermediate computed values in a set to identify repeating cycles without pointer rewiring.
3. **Phase 3: Longest Consecutive Sequence (LC #128 ⏳):** Boundary isolation. Demonstrates why naive walks degrade to $\mathcal{O}(N^2)$ and introduces the `x - 1 not in set` left-boundary guard.

---

## 🧭 4. 30-Second Decision Tree

```text
Title: Set Sequences 30-Second Archetype Decision Tree
========================================================================================
[ Problem Involves Set Membership, Deduplication, Continuous Sequences, or Cycles ]
│
├── 1. Involves DETECTING IF ANY DUPLICATE exists in an unsorted array?
│   └── ➔ [ARCHETYPE 1: MEMBERSHIP DEDUPLICATION]
│       └── Anchor: LC #217 (Contains Duplicate ⏳)
│       └── Invariant: Early return True on seen[x]; or len(nums) != len(set(nums))
│
├── 2. Involves DETECTING AN INFINITE REPEATING LOOP in computed transformations?
│   └── ➔ [ARCHETYPE 2: STATE CYCLE DETECTION]
│       └── Anchor: LC #202 (Happy Number ⏳)
│       └── Invariant: seen = set(); while n != 1: if n in seen: return False; seen.add(n)
│
└── 3. Involves FINDING THE LONGEST CONSECUTIVE SEQUENCE of integers in O(N) time?
    └── ➔ [ARCHETYPE 3: LONGEST CONSECUTIVE SEQUENCE]
        └── Anchor: LC #128 (Longest Consecutive Sequence ⏳)
        └── Invariant: Only initiate while curr + 1 loop if (num - 1) not in num_set
========================================================================================
```

---

## ⚡ 5. Archetype Matrix

| Archetype | Trigger Keywords | Core Invariant & Mechanism | Optimal Primitive | Anchor Problems |
| :--- | :--- | :--- | :--- | :--- |
| **1: Deduplication** | "Contains duplicate", "distinct elements", "find duplicates" | Early-exit loop: `if x in seen: return True`; or compare lengths | `set()` | LC #217 ⏳ |
| **2: Cycle Detection** | "Happy number", "repeating cycle", "infinite loop" | Compute next state; if state in `seen`: cycle detected; add to set | `set()` | LC #202 ⏳ |
| **3: Longest Sequence**| "Longest consecutive sequence", "O(n) time without sort" | Build set; filter for heads (`num - 1 not in s`); walk forward | `set()` | LC #128 ⏳ |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### 1. The True Chain Head Filter (LC #128)
1. **The Invariant Sentence:** An integer $X$ is the start of a consecutive sequence if and only if $X - 1$ is absent from the set; skipping non-head numbers ensures every element is traversed at most twice.
2. **The Head Detection Condition:**
   $$\text{if } (x - 1) \notin \text{num\_set}: \quad \text{Initiate streak count from } x$$
3. **The Streak Walk Sequence:**
   $$\text{curr} = x; \quad \text{streak} = 1$$
   $$\text{while } (\text{curr} + 1) \in \text{num\_set}: \quad \text{curr} += 1; \quad \text{streak} += 1$$
   $$\text{max\_streak} = \max(\text{max\_streak}, \text{streak})$$

### 2. State Cycle Invariant (LC #202)
1. **The Invariant Sentence:** Any deterministic transformation over finite state space must either terminate at the base state ($1$) or repeat an already-seen state, forming a cycle.
2. **The Sequence:**
   $$\text{while } n \ne 1 \text{ and } n \notin \text{seen}: \quad \text{seen.add}(n); \quad n = \text{sum\_sq\_digits}(n)$$
   $$\text{return } n == 1$$

---

## 🐍 7. Code Templates

### Template 1: Longest Consecutive Sequence (Linear Set Walk)
```python
def longest_consecutive_template(nums: list[int]) -> int:
    num_set = set(nums)
    max_streak = 0

    for num in num_set:
        # Check if num is the TRUE START of a sequence
        if num - 1 not in num_set:
            curr = num
            curr_streak = 1

            # Walk forward as long as consecutive elements exist
            while curr + 1 in num_set:
                curr += 1
                curr_streak += 1

            max_streak = max(max_streak, curr_streak)

    return max_streak
```

### Template 2: State Cycle Detection (Happy Number)
```python
def happy_number_template(n: int) -> bool:
    seen: set[int] = set()

    def get_next(val: int) -> int:
        total = 0
        while val > 0:
            val, digit = divmod(val, 10)
            total += digit * digit
        return total

    while n != 1 and n not in seen:
        seen.add(n)
        n = get_next(n)

    return n == 1
```

---

## 🔬 8. Python Memory Reality

```text
Title: CPython Set Implementation & Membership Probing
========================================================================================
1. Set Structure (Compact Table of Hashes):
   - A Python set is fundamentally a dict without values (keys only).
   - In CPython, setentry struct contains:
     [ Py_hash_t key_hash | PyObject *key ] (16 bytes per entry)
   - Extremely memory-compact; probing 'x in num_set' requires zero value pointer chasing.

2. Iterating Over set(nums) vs nums:
   - Always iterate 'for num in num_set:' instead of 'for num in nums:'!
   - If nums contains 100,000 duplicates of '1', iterating nums runs the head check
     100,000 times. Iterating num_set deduplicates input immediately.
========================================================================================
```

---

## ⚠️ 9. Trap Archive

### 1. Iterating Over List Instead of Set in Longest Consecutive
- **Mistake:** Writing `for num in nums:` instead of `for num in num_set:`.
- **Why It Fails:** If the input array has heavy duplicates (e.g. `[1, 1, 1, ..., 1]`), checking `num - 1 not in num_set` runs for every duplicate instance, increasing constant factor overhead by $1000\times$.
- **10-Second Recall Fix:** Always iterate over the deduplicated set: `for num in num_set:`.

### 2. The Naive Walk Quadratic TLE ($\mathcal{O}(N^2)$)
- **Mistake:** Removing the `if num - 1 not in num_set:` guard and walking for every element.
- **Why It Fails:** For an array like $[1, 2, 3, \dots, N]$, element 1 walks $N$ steps, element 2 walks $N-1$ steps, causing $\sum_{i=1}^N i = \mathcal{O}(N^2)$ operations and Time Limit Exceeded.
- **10-Second Recall Fix:** Enforce the left-boundary guard: only walk if `num - 1 not in num_set`.

### 3. Modifying Set During Iteration
- **Mistake:** Writing `for x in seen: if condition: seen.remove(x)`.
- **Why It Fails:** Python raises `RuntimeError: Set changed size during iteration`.
- **10-Second Recall Fix:** Iterate over a copy `for x in list(seen):` or build a new set.

### 4. Memory Expansion with Large Negative Integers
- **Mistake:** Trying to use an array boolean flag index instead of a hash set.
- **Why It Fails:** If input numbers include negative values or large extremes ($-10^9$ to $10^9$), an array cannot index them without shifting and huge memory waste.
- **10-Second Recall Fix:** Use `set()`, which handles arbitrary 64-bit signed integers automatically.

---

## 📚 10. Domain Problem Library

| # | Problem | LeetCode ID | Workspace Source File | Archetype | 1-Line Mental Model & Key Trap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Contains Duplicate** | LC #217 ⏳ | `code/set_sequences/08_lc217_contains_duplicate.py` ⏳ | Archetype 1: Deduplication | Hash set membership probe; compare `len(nums) != len(set(nums))` or early exit. |
| **02** | **Happy Number** | LC #202 ⏳ | `code/set_sequences/09_lc202_happy_number.py` ⏳ | Archetype 2: Cycle Detection | Track squared digit sums in `seen: set`; loop terminates at 1 or repeated state. |
| **03** | **Longest Consecutive**| LC #128 ⏳ | `code/set_sequences/10_lc128_longest_consecutive_sequence.py` ⏳ | Archetype 3: Longest Sequence | Only initiate forward walk from true chain heads (`num - 1 not in num_set`) in $\mathcal{O}(N)$. |

---

## 📎 11. Variation Notes Directory

- 📘 **[Set Membership Deduplication](set_sequences/01_membership_deduplication.md):** Set membership mechanics and early-exit detection.
- 📗 **[Longest Consecutive Boundaries](set_sequences/02_longest_consecutive_boundaries.md):** Left-boundary filtering, duplicate set iteration, and sequence extraction.
- 📕 **[State Space Cycle Detection](set_sequences/03_state_cycle_detection.md):** Numerical cycle detection (Happy Number) via visited state memory.
