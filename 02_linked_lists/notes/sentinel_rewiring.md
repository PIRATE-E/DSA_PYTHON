# 🧮 Sentinel Rewiring Master Cheat Sheet — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any Singly Linked List prompt involving insertion, deletion, filtering, or merging, identify the exact archetype, state its invariant and "way", and execute the clean $\mathcal{O}(1)$ auxiliary space implementation from memory.

---

## 🧠 1. Core Mental Paradigm of the Domain

Singly linked lists hold only forward pointers (`next`), making predecessor tracking and boundary modifications hazardous:

- **The Tow-Truck Hitch Metaphor (Sentinel Dummy Node):**
  Imagine a train of cars where car #1 is the Locomotive Engine (`head`). If you need to remove car #3, you simply uncouple car #2 and hook it directly to car #4 (`curr.next = curr.next.next`). But if you need to remove car #1 itself, the train has no preceding coupler! By attaching a **Tow-Truck (Dummy Node `dummy = ListNode(0, head)`)** in front of car #1, car #1 becomes an ordinary interior car. Deleting the head uses the exact same single-line logic as deleting any middle car: `dummy.next = dummy.next.next`.
- **The Zipper Junction Metaphor (Merge Sorted Lists):**
  Two sorted lines of train cars arrive at a switching junction. You park a stationary engine (`dummy = ListNode(0)`) and stand at its rear coupler as the yardmaster (`tail = dummy`). At each step, you compare the front cars of Track 1 and Track 2, latch the smaller car to your rear hook (`tail.next = smaller`), and step backward onto it (`tail = tail.next`). When one track is empty, you don't uncouple cars one by one—you latch your hook to the remaining train, and the **entire train couples in $\mathcal{O}(1)$ time**.
- **The Three Immutable Pointer Custody Laws:**
  1. *Cache Before Splicing:* If you mutate `curr.next` without saving its previous target, every downstream node is orphaned and swallowed by the garbage collector.
  2. *Attribute Mutation vs Name Rebinding:* `curr.next = target` changes physical wires in RAM; `curr = target` merely moves your finger.
  3. *Stationary Anchor vs Moving Cursor:* Always maintain a stationary reference (`dummy`) to return `dummy.next`; never move the anchor itself.

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Operation | Formal Name | What It Does | Complexity Target | Python Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| **Inspect Next** | `peek_next(node)` | Reads successor reference | $\mathcal{O}(1)$ time, $\mathcal{O}(1)$ space | `nxt = curr.next` |
| **Bypass Node** | `delete_after(curr)` | Excises `curr.next` from list | $\mathcal{O}(1)$ time, $\mathcal{O}(1)$ space | `curr.next = curr.next.next` |
| **Insert After** | `insert_after(curr, x)` | Splices node after `curr` | $\mathcal{O}(1)$ time, $\mathcal{O}(1)$ space | `new_node.next = curr.next; curr.next = new_node` |
| **Tail Hitch** | `append_tail(tail, x)` | Extends chain at moving end | $\mathcal{O}(1)$ time, $\mathcal{O}(1)$ space | `tail.next = x; tail = tail.next` |
| **Linear Search** | `find(head, val)` | Scans list for target node | $\mathcal{O}(N)$ time, $\mathcal{O}(1)$ space | `while curr and curr.val != val: curr = curr.next` |
| **Indexed Hop** | `get_at_index(idx)` | Steps to $k$-th node from head | $\mathcal{O}(K)$ time, $\mathcal{O}(1)$ space | `for _ in range(idx): curr = curr.next` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: Sentinel Rewiring Archetype Progression Curve
========================================================================================
Complexity
   ▲
   │                                              [Archetype 2: Zipper Merge]
   │                                            Multi-Chain Comparator & Whole-Hitch
   │                                                           (LC #21)
   │                                                              ▲
   │       [Archetype 1: Boundary Deletion]                       │
   │       Dummy Anchor & Conditional Advance                     │
   │               (LC #707, LC #203)                             │
   │                       ▲                                      │
   └───────────────────────┴──────────────────────────────────────┴─────────────────────►
                         Phase 1                                Phase 2
                      Gentle Slope                             Moderate
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Boundary Deletion & Anatomy (LC #707, LC #203):** Establishes the dummy anchor protocol (`dummy = ListNode(0, head)`). Eliminates null-pointer boundary branches when deleting the original head node or indexing list elements.
2. **Phase 2: Zipper Merge & Construction (LC #21):** Extends sentinel usage to output construction. Teaches stationary anchor vs moving cursor separation (`dummy` vs `tail`) and $\mathcal{O}(1)$ remainder attachment.

---

## 🧭 4. 30-Second Decision Tree

```text
Title: Sentinel Rewiring 30-Second Archetype Decision Tree
========================================================================================
[ Problem Involves Singly Linked List Insertion, Deletion, Filtering, or Merging ]
│
├── 1. Involves REMOVING NODES, FILTERING VALUES, or HEAD MUTATION?
│   └── ➔ [ARCHETYPE 1: SENTINEL BOUNDARY DELETION]
│       ├── Need basic CRUD design or index-based operations? ➔ LC #707 (Design Linked List)
│       └── Need filtering nodes matching target value? ➔ LC #203 (Remove Elements)
│       └── Invariant: Advance curr ONLY when no deletion occurs; return dummy.next
│
└── 2. Involves COMBINING MULTIPLE SORTED CHAINS or BUILDING FROM SCRATCH?
    └── ➔ [ARCHETYPE 2: ZIPPER MERGE & CONSTRUCTION]
        ├── Need merging two sorted lists in-place? ➔ LC #21 (Merge Two Sorted Lists)
        └── Need merging K sorted lists? ➔ ⏳ Deferred to Topic 6 (Heaps)
        └── Invariant: Compare heads, latch smaller to tail.next, hitch remainder in O(1)
========================================================================================
```

---

## ⚡ 5. Archetype Matrix

| Archetype | Trigger Keywords | Core Invariant & Mechanism | Sentinel Dummy Needed? | Anchor Problems |
| :--- | :--- | :--- | :--- | :--- |
| **1: Boundary Deletion** | "Remove elements", "delete node", "design linked list" | Anchor stationary `dummy`; inspect `curr.next`; bypass via `curr.next = curr.next.next`; advance only on `else` | **Mandatory** (`dummy = ListNode(0, head)`) | LC #203, LC #707 |
| **2: Zipper Merge** | "Merge two sorted lists", "combine lists", "splice chains" | Stationary `dummy` $+$ moving `tail`; latch smaller node to `tail.next`; hitch remainder in $\mathcal{O}(1)$ | **Mandatory** (`dummy = ListNode(0)`) | LC #21 |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### Archetype 1 — Sentinel Boundary Deletion (LC #203, LC #707)
1. **The Invariant Sentence:** The dummy node anchors memory before the list head so that deleting any node—including the first—is always executed as an interior bypass from a valid preceding node.
2. **The Deletion Sequence:**
   To excise a target node without losing downstream references:
   $$\text{curr.next} = \text{curr.next.next}$$
3. **The Conditional Advance Law:**
   If a deletion occurs, do NOT advance `curr`; the new `curr.next` has not yet been inspected. Advance `curr = curr.next` ONLY in the `else` branch.
4. **The Index Insertion Dance:**
   To insert `new_node` after `curr`:
   $$\text{new\_node.next} = \text{curr.next}$$
   $$\text{curr.next} = \text{new\_node}$$
5. **Return Invariant:**
   Always return `dummy.next` (the true head), never the variable `head` which may point to an excised node.

### Archetype 2 — Zipper Merge Construction (LC #21)
1. **The Invariant Sentence:** Maintaining a stationary sentinel anchor alongside an active tail cursor allows weaving two sorted chains together in $\mathcal{O}(M + N)$ time with $\mathcal{O}(1)$ auxiliary space.
2. **The Comparator Step:**
   While both `list1` and `list2` are non-null:
   $$\text{tail.next} = \text{list1 if list1.val} \le \text{list2.val else list2}$$
   $$\text{Advance the chosen list pointer to its next node}$$
   $$\text{tail} = \text{tail.next}$$
3. **The Whole-Train Hitch Invariant:**
   When either list is exhausted, attach the remaining non-empty chain in a single $\mathcal{O}(1)$ pointer assignment:
   $$\text{tail.next} = \text{list1 if list1 else list2}$$

---

## 🐍 7. Code Templates

### Template 1: Sentinel Boundary Deletion & Filtering (Archetype 1)
```python
def remove_elements_template(head: ListNode | None, target: int) -> ListNode | None:
    # Stationary anchor guards head deletion
    dummy = ListNode(0, head)
    curr = dummy

    while curr.next:
        if curr.next.val == target:
            # Bypass target node in O(1)
            curr.next = curr.next.next
        else:
            # Advance ONLY when no deletion occurs
            curr = curr.next

    return dummy.next
```

### Template 2: Zipper Merge Construction (Archetype 2)
```python
def zipper_merge_template(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    # Stationary anchor + active cursor
    dummy = ListNode(0)
    tail = dummy

    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next

    # O(1) Whole-Train Hitch: attach remaining chain
    tail.next = l1 if l1 else l2
    return dummy.next
```

---

## 🔬 8. Python Memory Reality

```text
Title: CPython Pointer Mutation vs Variable Rebinding in Singly Lists
========================================================================================
1. Memory Address Mutation (tail.next = list1):
   - Mutates the heap object's internal ob_item / attribute dictionary.
   - Modifies the actual physical wire connecting heap nodes in RAM.
   - The chain grows; all subsequent traversals follow this new wire.

2. Variable Rebinding (tail = list1):
   - Re-points the local namespace label 'tail' to a different memory address.
   - Mutates ZERO node attributes on the heap.
   - If used instead of tail.next, the downstream chain is disconnected and orphaned!

3. Garbage Collection on Bypass:
   - When curr.next = curr.next.next executes, the bypassed node's ob_refcnt drops by 1.
   - If no other variable points to it, CPython reclaims its memory immediately.

4. CPython Node Memory Footprint:
   - ListNode(val, next) is a full PyObject heap instance (~48 bytes):
     [ ob_refcnt (8B) | ob_type* (8B) | val reference (8B) | next reference (8B) ]
   - Scattered throughout virtual memory; dereferencing .next causes L1/L2 CPU cache misses.
========================================================================================
```

---

## ⚠️ 9. Trap Archive

### 1. Unconditional Cursor Advance on Deletion
- **Mistake:** Writing `curr = curr.next` immediately following `curr.next = curr.next.next`.
- **Why It Fails:** When two consecutive nodes hold the target value (e.g., `[1, 7, 7, 2]` removing 7), bypassing the first 7 brings the second 7 into `curr.next`. Advancing immediately skips inspecting this second 7 entirely.
- **10-Second Recall Fix:** Place `curr = curr.next` strictly inside the `else:` branch.

### 2. Returning Stale `head` Variable
- **Mistake:** Returning `head` instead of `dummy.next` at the conclusion of the function.
- **Why It Fails:** If the initial list node held the target value, the list was rewired to start at node 2, but the local variable `head` still points to the excised node 1.
- **10-Second Recall Fix:** Always return `dummy.next`.

### 3. Variable Rebinding Instead of Wire Mutation
- **Mistake:** Writing `tail = list1` instead of `tail.next = list1` when appending during merge.
- **Why It Fails:** `tail = list1` only repoints the local pointer variable without modifying `tail.next`, leaving the merged chain unattached.
- **10-Second Recall Fix:** Always mutate the node attribute: `tail.next = list1`, then advance `tail = tail.next`.

### 4. Redundant Remainder Traversal Loop
- **Mistake:** Using a `while list1:` loop to append remaining elements one-by-one after the main merge loop terminates.
- **Why It Fails:** Elements remaining in `list1` are already linked sequentially in heap memory; hopping through them incurs $\mathcal{O}(K)$ pointer writes instead of a single $\mathcal{O}(1)$ hitch.
- **10-Second Recall Fix:** Hitch the entire remainder in one line: `tail.next = list1 if list1 else list2`.

---

## 📚 10. Domain Problem Library

| # | Problem | LeetCode ID | Workspace Source File | Archetype | 1-Line Mental Model & Key Trap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Design Linked List** | LC #707 | [`01_singly_linked_list_design.py`](../code/singly_linked_list/01_singly_linked_list_design.py) | Archetype 1: Boundary Deletion | Dummy sentinel head $+$ integer size counter; validate index bounds $[0, \text{size})$. |
| **02** | **Remove Linked List Elements** | LC #203 | [`03_lc203_remove_elements.py`](../code/singly_linked_list/03_lc203_remove_elements.py) | Archetype 1: Boundary Deletion | Stationary `dummy = ListNode(0, head)`; bypass target nodes; advance `curr` only on `else`. |
| **03** | **Merge Two Sorted Lists** | LC #21 | [`04_lc21_merge_two_sorted_lists.py`](../code/singly_linked_list/04_lc21_merge_two_sorted_lists.py) | Archetype 2: Zipper Merge | Zipper comparator into `tail.next`; one-line remainder hitch `tail.next = list1 or list2`. |

---

## 📎 11. Variation Notes Directory

- 📘 **[Python Pointers & Memory Model](singly_linked_list/00_python_pointers_and_memory_model.md):** Deep breakdown of CPython `PyObject*`, object headers, heap references, and rebinding vs mutation.
- 📗 **[Node Anatomy & Fundamentals](singly_linked_list/01_fundamentals_node_anatomy.md):** Singly node structure, constructor patterns, and forward-link traversal.
- 📕 **[The Dummy Node Technique](singly_linked_list/02_dummy_node_technique.md):** Comprehensive derivation of sentinel node mechanics, tow-truck physical metaphor, and boundary bypass invariants.
- 📙 **[Merge Two Sorted Lists (The Zipper Merge)](singly_linked_list/04_merge_sorted_lists.md):** Step-by-step trace of dual train tracks, stationary anchor vs moving cursor, and $\mathcal{O}(1)$ remainder hitching.
