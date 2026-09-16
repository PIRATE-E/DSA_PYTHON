# 🔗 Doubly Linked List — Invariants & $O(1)$ Node Eviction

> **Core Identity:** Linear data structure where each node stores bidirectional pointers (`prev` and `next`), enabling $O(1)$ constant time removal of any arbitrary node when its reference is known.  
> **Master Anchor Problems:** Doubly Linked List from scratch, Design Browser History (LeetCode #1472), LRU Cache (LeetCode #146).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode LeetCode 146 — LRU Cache](https://youtu.be/7ABFKPK2hD4)** — Why Doubly Linked List $+$ Hash Map achieves $O(1)$ `get` and `put`.
- 🎥 **[NeetCode LeetCode 1472 — Design Browser History](https://youtu.be/mG3cU4l5Qk4)** — Browser back/forward navigation using a Doubly Linked List.

---

## 🌍 1. Physical Metaphor: The Browser Back / Forward Buttons & Two-Way Street

Imagine navigating web pages in your browser:
- You visit Page A $\to$ Page B $\to$ Page C.
- Clicking **Back** moves left (`curr = curr.prev`).
- Clicking **Forward** moves right (`curr = curr.next`).
- If you are on Page B and visit a new Page D, the old forward history (Page C) is severed and replaced!

```text
Title: Doubly Linked List Node Anatomy & Sentinel Sentinels

Sentinel Head (dummy_head) <═════════════════════════════════════════════> Sentinel Tail (dummy_tail)
┌──────────────┐          ┌──────────────┐          ┌──────────────┐          ┌──────────────┐
│ Prev: None   │ <─────── │ Prev: 0x100  │ <─────── │ Prev: 0x200  │ <─────── │ Prev: 0x300  │
│ Val: Head    │          │ Val: 10      │          │ Val: 20      │          │ Val: Tail    │
│ Next: 0x200  │ ───────> │ Next: 0x300  │ ───────> │ Next: 0x400  │ ───────> │ Next: None   │
└──────────────┘          └──────────────┘          └──────────────┘          └──────────────┘
  (dummy_head)                 (Node 1)                  (Node 2)               (dummy_tail)
```

---

## ⚡ 2. The $O(1)$ Arbitrary Node Removal Superpower

In a **Singly Linked List**, to delete node $X$, you must traverse from `head` to find the predecessor node in $O(N)$ time.  
In a **Doubly Linked List**, node $X$ already knows its predecessor (`X.prev`) and successor (`X.next`)! You can excise node $X$ in **$O(1)$ time**:

```python
def remove_node(node: 'DoublyListNode') -> None:
    """Removes a known node from the doubly linked list in O(1) time."""
    prev_node = node.prev
    next_node = node.next
    
    prev_node.next = next_node
    next_node.prev = prev_node
```

---

## 🏗️ 3. Doubly Linked List Node Class with Sentinels

```python
class DoublyListNode:
    def __init__(self, key: int = 0, val: int = 0):
        self.key = key
        self.val = val
        self.prev: DoublyListNode | None = None
        self.next: DoublyListNode | None = None

class DoublyLinkedList:
    def __init__(self):
        # Two dummy sentinel nodes eliminate ALL boundary if/else checks!
        self.head = DoublyListNode()
        self.tail = DoublyListNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def add_to_head(self, node: DoublyListNode) -> None:
        """Insert node immediately after dummy head (most recently used)."""
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def remove(self, node: DoublyListNode) -> None:
        """Remove any arbitrary node in O(1)."""
        node.prev.next = node.next
        node.next.prev = node.prev

    def pop_tail(self) -> DoublyListNode:
        """Remove and return the least recently used node (before dummy tail)."""
        lru_node = self.tail.prev
        self.remove(lru_node)
        return lru_node
```

---

## ⚠️ 4. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Doubly Linked List Practice

1. The Half-Connected Pointer Bug:
   - Mistake: Updating `node.prev.next = node.next` but forgetting `node.next.prev = node.prev`.
   - Why it fails: Forward traversal works, but reverse traversal encounters stale pointers or infinite loops.
   - Rule: Doubly list operations always come in PAIRS of 2 (forward link + backward link).

2. Sentinel Initialization Ordering Bug:
   - Mistake: `self.head.next = self.tail` without `self.tail.prev = self.head`.
   - Result: `tail.prev` remains None, causing AttributeError on the first `pop_tail()`.
```
