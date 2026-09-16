# 🔗 Singly Linked List — Node Anatomy, Memory Model & Operations

> **Core Identity:** Non-contiguous linear data structure composed of independent nodes scattered across heap memory, connected solely by pointer references (`node.next`).  
> **Master Anchor Problems:** Singly Linked List Implementation from scratch, Traversal, Insertion, and Deletion.

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode Linked Lists Beginner Crash Course](https://youtu.be/WwfhLC16bis)** — Visual comparison between arrays (contiguous memory) and linked lists (pointer nodes).
- 🎥 **[CS Dojo Introduction to Linked Lists](https://youtu.be/njTh_OwMljA)** — Intuitive memory box diagrams for head, node, and next pointers.

---

## 🌍 1. Physical Metaphor: The Scavenger Hunt & Train Cars

### The Scavenger Hunt Clue Cards
- In an **Array**, people stand shoulder-to-shoulder in numbered theater seats (Index 0, 1, 2, 3). You can immediately tap seat #4 in $O(1)$ time.
- In a **Linked List**, you are on a **Scavenger Hunt**. Clue card #1 is in the kitchen and says: *"Go to the garage"*. In the garage, clue card #2 says: *"Go to the attic"*.
- You **cannot jump directly to the attic** without visiting the kitchen and garage first! This is why accessing index $K$ takes $O(K)$ linear time.

```text
Title: Memory Layout Comparison: Array vs Linked List

Array (Contiguous Memory Block):
[ 0x100: 10 ] [ 0x104: 20 ] [ 0x108: 30 ]  <-- Math: 0x100 + (index * 4) in O(1)!

Linked List (Scattered Heap Memory Nodes):
┌──────────────┐       ┌──────────────┐       ┌──────────────┐
│ Val: 10      │       │ Val: 20      │       │ Val: 30      │
│ Next: 0x850  ├──────>│ Next: 0x320  ├──────>│ Next: None   │
└──────────────┘       └──────────────┘       └──────────────┘
 (at 0x100)             (at 0x850)             (at 0x320)
```

---

## 🔑 2. Core Node Class & Operations Complexity

```python
class ListNode:
    def __init__(self, val: int = 0, next: 'ListNode' = None):
        self.val = val
        self.next = next
```

### Time Complexity Comparison: Array vs Linked List
| Operation | Array (`list`) | Linked List | Why Linked List Wins / Loses |
| :--- | :--- | :--- | :--- |
| **Access / Lookup by Index** | **$O(1)$** | **$O(N)$** | Must traverse $N$ pointer links sequentially |
| **Insert / Delete at Head** | **$O(N)$** (Shifts all elements) | **$O(1)$** | Just re-point `new_node.next = head; head = new_node` |
| **Insert / Delete at Known Node** | **$O(N)$** (Shifts elements) | **$O(1)$** | Just re-point `prev.next = curr.next` |
| **Search by Value** | **$O(N)$** | **$O(N)$** | Sequential linear scan |

---

## 🏗️ 3. Core Pointer Operations (Insert & Delete)

### 1. Insert at Head ($O(1)$)
```python
def insert_at_head(head: ListNode | None, val: int) -> ListNode:
    new_node = ListNode(val)
    new_node.next = head
    return new_node
```

### 2. Delete a Node with Given Value ($O(N)$ search, $O(1)$ splice)
```python
def delete_node(head: ListNode | None, target: int) -> ListNode | None:
    dummy = ListNode(0, head)
    curr = dummy
    while curr.next:
        if curr.next.val == target:
            curr.next = curr.next.next  # Bypass target node
            break
        curr = curr.next
    return dummy.next
```

---

## ⚠️ 4. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Node Anatomy & Traversal Practice

1. The Dangling Tail Trap:
   - Mistake: Forgetting to set the new tail's `next` to `None` when shortening a list.
   - Why it fails: Python keeps traversing old nodes if `.next` points to old structures.

2. Breaking the Chain Before Saving (Severed Link):
   - Mistake: `curr.next = new_node` before pointing `new_node.next = curr.next`.
   - Why it fails: Once you overwrite `curr.next`, the entire rest of the list is severed and permanently lost in memory!
   - Correct Order: ALWAYS hook the new node to the downstream list FIRST (`new_node.next = curr.next`), THEN point upstream to the new node (`curr.next = new_node`).
```
