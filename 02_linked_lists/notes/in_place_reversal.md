# 🔄 In-Place Reversal Master Cheat Sheet — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any In-Place Reversal interview prompt, identify whether the reversal targets the whole list, a subsegment $[L, R]$, or batches of $K$, execute the clean $\mathcal{O}(1)$ space pointer dance, and return the correct head without lost node references.

---

## 🧠 1. Core Mental Paradigm of the Domain

In-Place Reversal modifies the topological direction of pointer arrows directly inside heap memory without creating new `ListNode` instances or copying node values.

- **The Bucket Brigade Link Flipping Metaphor (Whole List):**
  Imagine three workers standing along a pipeline: `prev`, `curr`, and `nxt`. To reverse the flow of the pipe, `curr` must disconnect its forward pipe and weld it backward to `prev`. But before cutting the forward pipe, worker `nxt` must firmly grab `curr.next`. Once the weld is secure, all workers take one synchronized step forward.
- **The Bookshelf Sliding-Slot Metaphor (Subsegment Leapfrog):**
  Imagine books lined up on a shelf between positions $L$ and $R$. Instead of pulling out the entire block and inverting it, you keep the first book `start` pinned in place. For every step, you pull the book immediately following `start` (`then = start.next`) and insert it directly at the front of the subsegment (`pre.next = then`). With each leap, the reversed segment grows leftward while `start` naturally shifts to the end of the subsegment.

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Stride / Action | Formal Operation | What It Does | Complexity Target | Python Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| **Save Forward Wire** | `nxt = curr.next` | Preserves downstream list before overwriting connection | $\mathcal{O}(1)$ step | `nxt = curr.next` |
| **Invert Backward Wire**| `curr.next = prev` | Rewires current node's pointer backward | $\mathcal{O}(1)$ step | `curr.next = prev` |
| **Leapfrog Detach** | `start.next = then.next`| Bypasses the leaping node, stitching start to downstream | $\mathcal{O}(1)$ step | `start.next = then.next` |
| **Head-Insert Splicing**| `then.next = pre.next` | Inserts leaping node immediately after subsegment boundary | $\mathcal{O}(1)$ step | `then.next = pre.next; pre.next = then` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: In-Place Reversal Cognitive Difficulty Progression
========================================================================================
Complexity
   ▲
   │                                                     [Archetype 2C]
   │                                                 K-Group Batch Reversal
   │                                                        (LC #25)
   │                                                            ▲
   │                                                            │
   │                                    [Archetype 2B]          │
   │                                Subsegment Leapfrog [L, R]  │
   │                                         (LC #92)           │
   │                                            ▲               │
   │       [Archetype 2A]                       │               │
   │     Whole-List Brigade                     │               │
   │          (LC #206)                         │               │
   │              ▲                             │               │
   └──────────────┴─────────────────────────────┴───────────────┴───────────────────────►
               Phase 1                       Phase 2         Phase 3
             (Whole List)                  (Subsegment)     (K-Group)
             Gentle Slope                    Moderate      Steep/Deferred
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Whole-List Reversal (LC #206):** Foundation of pointer custody. Teaches the 3-pointer brigade (`prev`, `curr`, `nxt`), terminating when `curr is None`.
2. **Phase 2: Subsegment Reversal (LC #92):** Stationary boundary control. Fixes `pre` and `start`, using the 4-step leapfrog dance to avoid disconnecting boundary anchors.
3. **Phase 3: K-Group Batch Reversal (LC #25 ⏳ Deferred):** Modular batch orchestration. Counts $K$ nodes ahead; reverses complete groups while leaving fractional remainders untouched.

---

## 🧭 4. 30-Second Decision Tree

```text
Title: 30-Second In-Place Reversal Decision Tree
========================================================================================
[ Problem Prompt Involving Reversing Linked List Pointers or Reordering Orientations ]
│
├── 1. Need REVERSING ENTIRE LIST from head to tail?
│   └── ➔ Archetype 2A: Whole-List 3-Pointer Brigade (LC #206)
│       ├── Strategy: prev = None, curr = head; sweep to the end
│       ├── Action: nxt = curr.next; curr.next = prev; prev = curr; curr = nxt
│       ├── Return: prev (becomes new head of reversed list)
│       └── Sentinel Dummy: Not needed
│
├── 2. Need REVERSING SUBSEGMENT BETWEEN POSITIONS Left AND Right?
│   └── ➔ Archetype 2B: Subsegment Head-Insertion Leapfrog (LC #92)
│       ├── Strategy: Advance pre to Left - 1; start = pre.next
│       ├── Action: Leapfrog (right - left) times: then = start.next; start.next = then.next...
│       ├── Return: dummy.next (guards against Left = 1 head demotion)
│       └── Sentinel Dummy: MANDATORY (dummy = ListNode(0, head))
│
└── 3. Need REVERSING IN CONSECUTIVE BATCHES OF K NODES?
    └── ➔ Archetype 2C: K-Group Batch Reversal (LC #25 ⏳ Deferred)
        ├── Strategy: Count K nodes; if remaining < K, stop; else reverse K nodes
        └── Sentinel Dummy: MANDATORY
========================================================================================
```

---

## ⚡ 5. Archetype Matrix

| Archetype Family | Trigger Keywords | Core Invariant & Mechanics | Moving Pointers? | Dummy Node Needed? | Anchor Problems |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **2A: Whole List** | "Reverse linked list", "invert list direction" | 3-pointer brigade: `prev`, `curr`, `nxt` sweep sequentially to the end. `prev` becomes new head. | **YES**: `prev`, `curr`, `nxt` advance | No (`prev = None`) | LC #206 |
| **2B: Subsegment** | "Reverse between left and right", "reverse sublist" | Stationary leapfrog: `pre` and `start` remain fixed; `then` repeatedly leaps to `pre.next`. | **NO**: `pre` & `start` are stationary! | **Mandatory** (Guards $L=1$) | LC #92 |
| **2C: K-Group** | "Reverse nodes in k-group", "reverse every k elements" | Batch check: Verify $\ge K$ nodes remain; reverse group in-place; link tail to next batch. | Hybrid | **Mandatory** | LC #25 ⏳ |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### 1. Whole-List 3-Pointer Brigade Dance (LC #206)
- **The Way:** Cache the forward neighbor `nxt`, flip the current node's pointer backward to `prev`, step `prev` forward to `curr`, and advance `curr` to `nxt`. Repeat until `curr` becomes `None`.
- **The 4-Step Pointer Dance:**
  $$\text{nxt} = \text{curr.next}$$
  $$\text{curr.next} = \text{prev}$$
  $$\text{prev} = \text{curr}$$
  $$\text{curr} = \text{nxt}$$
- **Termination Invariant:** When `curr is None`, `prev` points to the new head of the reversed list.

### 2. Subsegment Head-Insertion Leapfrog 4-Step (LC #92)
- **The Way:** Position `pre` at index $L - 1$. Define `start = pre.next`. For $(R - L)$ iterations, peel the node immediately following `start` (`then = start.next`) and insert it directly after `pre`.
- **The 4-Step Leapfrog Dance:**
  $$\text{then} = \text{start.next}$$
  $$\text{start.next} = \text{then.next}$$
  $$\text{then.next} = \text{pre.next}$$
  $$\text{pre.next} = \text{then}$$
- **Stationary Invariant:** Notice that `pre` and `start` NEVER advance! `start` naturally sinks to the end of the reversed subsegment as new nodes leap in front of it.

---

## 🐍 7. Code Templates

### Template 1: Whole-List Reversal (LC #206)
```python
def reverse_linked_list(head: ListNode) -> ListNode | None:
    """Reverses entire linked list in-place using 3-pointer brigade."""
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev
```

### Template 2: Subsegment Reversal Leapfrog (LC #92)
```python
def reverse_between(head: ListNode, left: int, right: int) -> ListNode:
    """Reverses subsegment [left, right] in-place using stationary leapfrog."""
    if not head or left == right:
        return head
    dummy = ListNode(0, head)
    pre = dummy
    for _ in range(left - 1):
        pre = pre.next
    start = pre.next
    for _ in range(right - left):
        then = start.next
        start.next = then.next
        then.next = pre.next
        pre.next = then
    return dummy.next
```

---

## 🔬 8. Python Memory Reality

```text
Title: In-Place Link Inversion & Reference Mutation in RAM
========================================================================================
1. Zero Memory Reallocation:
   Reversing a linked list creates ZERO new ListNode instances in heap memory.
   The memory footprint is strictly O(1) auxiliary space (storing local pointers prev, curr, nxt).

2. Rebinding vs Mutation Distinction:
   - curr = nxt: Rebinds the local variable name 'curr' to a different node object (0 byte heap change).
   - curr.next = prev: Mutates the internal 8-byte pointer slot inside the heap node itself!
   If curr.next is mutated before nxt = curr.next is executed, all downstream nodes are severed.

3. Head Demotion Danger:
   When left == 1, the original head node gets pushed deeper into the list.
   Returning 'head' returns a demoted middle node! Returning 'dummy.next' safely returns the new head.
========================================================================================
```

---

## ⚠️ 9. Trap Archive

### 1. Head Demotion Return Trap (LC #92)
- **Mistake:** In subsegment reversal, returning `return head` at the end of the function.
- **Why It Fails:** If $L = 1$, the original `head` is demoted and becomes the *tail* of the reversed subsegment! Returning `head` truncates the front of the list, returning only the suffix.
- **10-Second Recall Fix:** Always construct `dummy = ListNode(0, head)` and return `dummy.next`.

### 2. Premature Pointer Overwrite
- **Mistake:** Writing `curr.next = prev` before caching `nxt = curr.next`.
- **Why It Fails:** Overwriting `curr.next` immediately destroys the only forward link to the rest of the list. The remaining nodes become unreachable in virtual memory.
- **10-Second Recall Fix:** Line 1 of every reversal loop MUST be: `nxt = curr.next`.

### 3. The "Why Doesn't `curr` Advance?" Leapfrog Confusion
- **Mistake:** Adding `start = start.next` inside the subsegment leapfrog loop.
- **Why It Fails:** In leapfrog head-insertion, `start` must remain stationary because it represents the anchor after which new nodes are pulled. Advancing `start` breaks the leapfrog geometry and scrambles list order.
- **10-Second Recall Fix:** In Template 2, `pre` and `start` never advance inside the loop. Only `then` moves.

### 4. Single-Node or Equal Boundary No-Op Trap
- **Mistake:** Executing reversal logic when `left == right` or list length is 1.
- **Why It Fails:** Reversing a 1-node subsegment should be an instant no-op, but loop execution can create self-referencing loops if not guarded.
- **10-Second Recall Fix:** Add early guard: `if not head or left == right: return head`.

---

## 📚 10. Domain Problem Library

| # | Problem | LeetCode ID | Workspace Source File | Archetype | 1-Line Mental Model & Key Trap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Reverse Linked List** | LC #206 | [`02_lc206_reverse_linked_list.py`](../code/singly_linked_list/02_lc206_reverse_linked_list.py) | Archetype 2A: Whole List | 3-pointer brigade (`prev, curr, nxt`); cache forward wire before inverting pointer. |
| **02** | **Reverse Linked List II** | LC #92 | [`06_lc92_reverse_linked_list_ii.py`](../code/singly_linked_list/06_lc92_reverse_linked_list_ii.py) | Archetype 2B: Subsegment | Stationary leapfrog: `pre` and `start` stay fixed; peel `then = start.next`; return `dummy.next`. |
| **03** | **Reverse Nodes in k-Group** | LC #25 | — | Archetype 2C: K-Group Batch | Count $K$ nodes; reverse subsegment; connect tail to next batch. `⏳ Deferred`. |

---

## 📎 11. Variation Notes Directory

- 📘 **[Whole-List Reversal Guide](in_place_reversal/01_whole_list_reversal.md):** 3-pointer brigade walkthrough, memory state transitions, and step-by-step traces.
- 📗 **[Subsegment Reversal Guide](in_place_reversal/02_subsegment_reversal.md):** Head-insertion leapfrog mechanics, why `start` stays stationary, and head demotion defense.
