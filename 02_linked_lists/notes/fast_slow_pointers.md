# 🐢🐇 Fast & Slow Pointers Master Cheat Sheet — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any Fast & Slow Pointers interview prompt, identify the exact archetype, state the relative-speed or caliper-gap invariant, determine whether a Sentinel dummy is needed, and execute the clean $\mathcal{O}(N)$ time and $\mathcal{O}(1)$ space solution from memory.

---

## 🧠 1. Core Mental Paradigm of the Domain

Fast & Slow Pointers (Two-Pointer Speed & Distance Disparity) resolves linear and cyclic coordinate problems in a single pass without extra memory allocation.

- **The Runway and Holding Loop Metaphor (Cycle Entrance):**
  Imagine an airplane approaching an airport along a linear runway of length $L_1$, which leads into a circular holding loop of circumference $C$. When two planes enter the loop at speeds $2\times$ and $1\times$, the faster plane laps the slower plane, meeting at a distance $L_2$ inside the loop. The remaining distance around the loop back to the entrance is $C - L_2$. Because $L_1 = C - L_2$, sending a new plane from the runway start at speed $1\times$ while the slow plane continues around the loop at speed $1\times$ guarantees they collide precisely at the runway-loop junction.
- **The Measuring Caliper Metaphor (Fixed Distance Gap):**
  Imagine a rigid drafting caliper with two prongs spaced exactly $N$ inches apart. To find the $N$-th item from the end of a shelf without measuring the shelf's length first, place the leading prong $N$ units ahead of the trailing prong, then slide the caliper forward until the lead prong falls off the edge. The trailing prong rests squarely on the target.

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Stride / Action | Formal Rate | What It Does | Complexity Target | Python Primitive |
| :--- | :--- | :--- | :--- | :--- |
| **Speed Disparity (2x vs 1x)** | $\Delta v = 1$ step/tick | Advances `fast` by 2, `slow` by 1; closes gap by 1 | $\mathcal{O}(1)$ step / $\mathcal{O}(N)$ total | `slow = slow.next; fast = fast.next.next` |
| **Caliper Advance** | Lead of $N$ steps | Moves `fast` $N$ steps ahead, creating static gap | $\mathcal{O}(N)$ setup / $\mathcal{O}(1)$ space | `for _ in range(n): fast = fast.next` |
| **Cycle Convergence** | Catch-up in $\le C$ ticks | Traps `fast` and `slow` inside loop until intersection | $\mathcal{O}(L_1 + C) = \mathcal{O}(N)$ | `while fast != slow:` |
| **Entrance Step (1x vs 1x)** | Both $1\times$ speed | Walks `slow` from head, `fast` from meeting point | $\mathcal{O}(L_1)$ steps to junction | `slow = slow.next; fast = fast.next` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: Fast & Slow Pointers Cognitive Difficulty Progression
========================================================================================
Complexity
   ▲
   │                                                     [Archetype 4]
   │                                                Composite Mid + Inversion
   │                                                    (LC #234, LC #143)
   │                                                            ▲
   │                                    [Archetype 3]           │
   │                               Cycle Entrance Law (a = c)   │
   │                                         (LC #142)          │
   │                                            ▲               │
   │                    [Archetype 2]           │               │
   │                 Fixed Caliper Gap          │               │
   │                      (LC #19)              │               │
   │                         ▲                  │               │
   │       [Archetype 1]     │                  │               │
   │     Midpoint & Cycle    │                  │               │
   │     (LC #876, LC #141)  │                  │               │
   │             ▲           │                  │               │
   └─────────────┴───────────┴──────────────────┴───────────────┴───────────────────────►
              Phase 1     Phase 2            Phase 3         Phase 4
            (Mid & Exists) (Caliper)        (Entrance)     (Composite)
              Gentle      Moderate            Steep           Boss
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Midpoint & Cycle Existence (LC #876, LC #141):** Basic relative speed. Proves closing speed $\Delta v = 1$ prevents overshooting, and $2\times$ speed reaches midpoint $\lfloor N/2 \rfloor$.
2. **Phase 2: Fixed Caliper Gap (LC #19):** Distance disparity. Launches `fast` $N$ steps ahead from a sentinel dummy to position `slow` at the immediate predecessor of the $N$-th node from the end.
3. **Phase 3: Cycle Entrance Law (LC #142):** Rigorous mathematical derivation. Connects meeting distance to runway length ($L_1 = C - L_2$), deriving the dual-$1\times$ convergence proof.
4. **Phase 4: Composite Midpoint & Inversion (LC #234, LC #143):** Multiphase pipeline. Synthesizes midpoint finding, in-place second-half reversal, and zipper comparison or interleaving.

---

## 🧭 4. 30-Second Decision Tree

```text
Title: 30-Second Fast & Slow Pointers Decision Tree
========================================================================================
[ Problem Prompt Involving Linear Linked List Coordinates / Cycles / Symmetry ]
│
├── 1. Need REMOVING N-TH NODE FROM END of list?
│   └── ➔ Archetype 2: Fixed Caliper Gap (LC #19)
│       ├── Strategy: Dummy node guards head; launch fast n + 1 steps ahead
│       ├── Action: Slide slow and fast in lockstep; rewire slow.next = slow.next.next
│       └── Sentinel Dummy: MANDATORY (guards deletion of first node)
│
├── 2. Need FINDING THE MIDDLE NODE of a list?
│   └── ➔ Archetype 1A: Hare & Tortoise Midpoint (LC #876)
│       ├── Strategy: fast moves 2 steps, slow moves 1 step
│       ├── Condition: while fast and fast.next:
│       └── Sentinel Dummy: Not needed (starts at head)
│
├── 3. Need CHECKING IF A CYCLE EXISTS in a list?
│   └── ➔ Archetype 1B: Floyd's Cycle Detection (LC #141)
│       ├── Strategy: fast=2x, slow=1x; if fast hits None -> No cycle
│       ├── Condition: if fast is slow -> Cycle exists!
│       └── Sentinel Dummy: Not needed
│
├── 4. Need LOCATING THE EXACT CYCLE ENTRANCE NODE?
│   └── ➔ Archetype 3: Floyd's Cycle Entrance Law (LC #142)
│       ├── Phase 1: Detect collision using fast=2x, slow=1x
│       ├── Phase 2: Reset slow to head; advance BOTH at 1x until slow is fast
│       └── Mathematical Invariant: a = c (Runway = Loop Remainder)
│
└── 5. Need PALINDROME VERIFICATION or ACCORDION REORDERING?
    └── ➔ Archetype 4: Composite Midpoint + In-Place Reversal (LC #234, LC #143)
        ├── Step 1: Find midpoint using slow/fast (Archetype 1A)
        ├── Step 2: Reverse second half in-place using 3-pointer brigade
        └── Step 3: Zipper compare (Palindrome) or zipper interleave (Reorder)
========================================================================================
```

---

## ⚡ 5. Archetype Matrix

| Archetype Family | Trigger Keywords | Core Invariant & Mechanics | Sentinel Dummy Needed? | Anchor Problems |
| :--- | :--- | :--- | :--- | :--- |
| **1A: Midpoint Finding** | "Middle of linked list", "split list in halves" | $2\times$ speed disparity: When `fast` reaches end, `slow` is at $\lfloor N/2 \rfloor$. | No | LC #876 |
| **1B: Cycle Existence** | "Linked list cycle", "has cycle", "circular loop" | Relative speed $\Delta v = 1$: Distance between pointers shrinks by 1 each step. Collision guaranteed. | No | LC #141 |
| **2: Fixed Caliper Gap** | "Remove nth node from end", "k-th node from tail" | Static caliper: Advance `fast` $N + 1$ steps ahead from dummy; slide both in lockstep. `slow` stops at $(N-1)$-th. | **Mandatory** (`dummy = ListNode(0, head)`) | LC #19 |
| **3: Cycle Entrance** | "Find cycle start", "cycle entrance node", "loop junction" | Mathematical Law $L_1 = C - L_2$: Collision point $\to$ Reset `slow = head` $\to$ advance both at $1\times$. | No | LC #142 |
| **4: Composite Pipeline** | "Palindrome linked list", "reorder list in-place" | Multiphase composition: 1. Midpoint $\to$ 2. Reverse second half $\to$ 3. Zipper traverse. | Optional | LC #234, LC #143 |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### 1. Midpoint Invariant (Odd vs Even Length)
- **The Way:** `fast` hops 2 nodes while `slow` hops 1 node. For even-length lists ($N=4$), checking `while fast and fast.next:` lands `slow` at the second middle (index 2).
- **Loop Invariant:**
  $$\text{while } fast \text{ and } fast.next: \quad slow = slow.next; \quad fast = fast.next.next$$

### 2. Relative Speed Closing Law
- **The Way:** In a cyclic list of circumference $C$, the distance between `fast` and `slow` decreases by exactly 1 node per iteration. Because the step difference is $\Delta v = 2 - 1 = 1$, `fast` can never hop over `slow`; they must collide within $C$ steps of entering the loop.
- **Formula:**
  $$\text{Closing Speed} = v_{fast} - v_{slow} = 2 - 1 = 1 \text{ node/iteration}$$

### 3. Cycle Entrance Mathematical Law ($L_1 = C - L_2 \implies a = c$)
- **The Way:** Let $L_1$ be runway length (head to cycle entrance). Let $L_2$ be distance from entrance to collision point.
- **Proof:**
  $$\text{dist}(slow) = L_1 + L_2$$
  $$\text{dist}(fast) = L_1 + kC + L_2 \quad (k \ge 1)$$
  Since $v_{fast} = 2 \cdot v_{slow} \implies 2(L_1 + L_2) = L_1 + kC + L_2$
  $$L_1 + L_2 = kC \implies L_1 = kC - L_2 = (k - 1)C + (C - L_2)$$
  For $k = 1$: $L_1 = C - L_2$. The distance from `head` to the entrance ($L_1$) equals the distance from the collision point to the entrance ($C - L_2$).
- **Convergence Rule:**
  $$\text{slow} = head; \quad \text{while } slow \ne fast: \quad slow = slow.next; \quad fast = fast.next$$

### 4. Fixed Caliper Gap Formula
- **The Way:** To delete the $N$-th node from the end, `slow` must stop at the $(N+1)$-th node from the end (the predecessor). Launch `fast` from `dummy` and advance $N + 1$ times.
- **Formula:**
  $$\text{Gap} = \text{index}(fast) - \text{index}(slow) = N + 1$$
  $$\text{when } fast \text{ is } None \implies slow \text{ is at predecessor of target}$$

---

## 🐍 7. Code Templates

### Template 1: Hare & Tortoise Midpoint (LC #876)
```python
def find_middle_node(head: ListNode) -> ListNode:
    """Finds second middle node of a linked list using 2x/1x pointers."""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

### Template 2: Floyd's Cycle Detection & Entrance (LC #141, LC #142)
```python
def detect_cycle_entrance(head: ListNode) -> ListNode | None:
    """Detects if cycle exists, returning entrance node or None."""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            # Phase 2: Reset slow to head, walk both at 1x
            slow = head
            while slow is not fast:
                slow = slow.next
                fast = fast.next
            return slow
    return None
```

### Template 3: Fixed Caliper Gap (LC #19)
```python
def remove_nth_from_end(head: ListNode, n: int) -> ListNode:
    """Removes n-th node from end of linked list using caliper gap."""
    dummy = ListNode(0, head)
    slow = fast = dummy
    for _ in range(n + 1):
        fast = fast.next
    while fast:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next
```

### Template 4: Composite Palindrome Verification (LC #234)
```python
def is_palindrome_list(head: ListNode) -> bool:
    """Checks if linked list values form a palindrome in O(1) space."""
    if not head or not head.next:
        return True
    # Step 1: Find midpoint
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    # Step 2: In-place reverse second half
    prev = None
    curr = slow
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    # Step 3: Compare halves
    left, right = head, prev
    while right:
        if left.val != right.val:
            return False
        left = left.next
        right = right.next
    return True
```

---

## 🔬 8. Python Memory Reality

```text
Title: Fast & Slow Pointer Identity & Reference Comparison
========================================================================================
1. Object Identity Comparison (slow is fast):
   Always write: if slow is fast:
   Never write:  if slow == fast:
   In Python, == invokes ListNode.__eq__. If custom equality compares node.val, two
   different nodes with the same value (e.g., nodeA(1) and nodeB(1)) will falsely trigger
   a cycle detection collision! The 'is' operator checks direct 64-bit PyObject* addresses.

2. Null Pointer Dereference Defense:
   Always check both: while fast and fast.next:
   If list length is even, fast lands on None. Evaluating fast.next without checking fast
   triggers an AttributeError: 'NoneType' object has no attribute 'next'.
========================================================================================
```

---

## ⚠️ 9. Trap Archive

### 1. Step-0 Suffocation (`while fast != slow`)
- **Mistake:** Initializing `slow = head; fast = head` and checking `while slow != fast:` immediately.
- **Why It Fails:** At initialization (step 0), `slow` and `fast` both reference `head`. The loop condition `slow != fast` evaluates to `False` on line 1, immediately terminating before a single step is taken!
- **10-Second Recall Fix:** Advance `slow = slow.next; fast = fast.next.next` *before* the while loop, or check `while fast and fast.next:` and test `if slow is fast:` inside.

### 2. Modulo Frequency Stride vs Physical Hop
- **Mistake:** Assuming `fast = fast.next.next` works on lists of length 1 or 2 without boundary protection.
- **Why It Fails:** If `fast.next` is `None` (list of length 1), calling `fast.next.next` attempts to access `.next` on `NoneType`, crashing with `AttributeError`.
- **10-Second Recall Fix:** Guard loop condition: `while fast and fast.next:`.

### 3. Insertion Pointer Leap Misstep in Reorder List (LC #143)
- **Mistake:** In zipper-interleaving two list halves, writing `p1.next = p2; p1 = p1.next` before caching the original `p1.next`.
- **Why It Fails:** Overwriting `p1.next` severs the rest of the first list half, causing all remaining nodes to be lost permanently.
- **10-Second Recall Fix:** Cache both forward references before rewiring: `t1, t2 = p1.next, p2.next; p1.next = p2; p2.next = t1; p1, p2 = t1, t2`.

### 4. Off-by-One Caliper Gap in Remove Nth from End (LC #19)
- **Mistake:** Advancing `fast` by $N$ steps instead of $N + 1$ steps from `dummy`.
- **Why It Fails:** Advancing $N$ steps stops `slow` on the target node itself, rather than its predecessor. You cannot delete a node if you are standing on it.
- **10-Second Recall Fix:** Advance `fast` by $N + 1$ steps from `dummy`, so `slow` stops on the $(N+1)$-th node from the end.

---

## 📚 10. Domain Problem Library

| # | Problem | LeetCode ID | Workspace Source File | Archetype | 1-Line Mental Model & Key Trap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Middle of Linked List** | LC #876 | [`07_lc876_middle_of_linked_list.py`](../code/fast_slow_pointers/07_lc876_middle_of_linked_list.py) | Archetype 1A: Midpoint | $2\times$ vs $1\times$ speed gap; `while fast and fast.next` lands `slow` at second middle. |
| **02** | **Linked List Cycle** | LC #141 | [`08_lc141_linked_list_cycle.py`](../code/fast_slow_pointers/08_lc141_linked_list_cycle.py) | Archetype 1B: Cycle Existence | Relative speed $\Delta v = 1$ ensures collision; compare with `is` operator. |
| **03** | **Linked List Cycle II** | LC #142 | [`09_lc142_linked_list_cycle_ii.py`](../code/fast_slow_pointers/09_lc142_linked_list_cycle_ii.py) | Archetype 3: Cycle Entrance | Mathematical law $L_1 = C - L_2$; collision $\to$ reset `slow` to head $\to$ advance both at $1\times$. |
| **04** | **Remove Nth Node from End** | LC #19 | [`05_lc19_remove_nth_node_from_end.py`](../code/singly_linked_list/05_lc19_remove_nth_node_from_end.py) | Archetype 2: Caliper Gap | Launch `fast` $N+1$ steps from dummy; `slow` stops at predecessor. |
| **05** | **Palindrome Linked List** | LC #234 | [`10_lc234_palindrome_linked_list.py`](../code/fast_slow_pointers/10_lc234_palindrome_linked_list.py) | Archetype 4: Composite Mid+Rev | 3-phase pipeline: 1. Midpoint $\to$ 2. Reverse second half $\to$ 3. Linear comparison. |
| **06** | **Reorder List** | LC #143 | [`11_lc143_reorder_list.py`](../code/fast_slow_pointers/11_lc143_reorder_list.py) | Archetype 4: Composite Accordion | 3-phase pipeline: Midpoint $\to$ reverse second half $\to$ zipper interleave. Cache `p1.next, p2.next`. |

---

## 📎 11. Variation Notes Directory

- 📘 **[Middle of Linked List Guide](fast_slow_pointers/01_middle_of_list.md):** Odd vs even list termination, first vs second middle nodes.
- 📗 **[Floyd's Cycle Detection & Entrance Guide](fast_slow_pointers/02_cycle_detection_floyd.md):** Mathematical derivation of loop closure and the $a = c$ entrance proof.
