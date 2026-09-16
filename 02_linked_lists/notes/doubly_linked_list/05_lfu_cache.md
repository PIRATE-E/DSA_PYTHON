# 👑 Doubly Linked List — LFU Cache (LeetCode #460)

> **Core Identity:** The crowning final boss of Topic 2. Implements a **Least Frequently Used (LFU)** eviction policy in strict $O(1)$ time by coordinating dual hash maps with dynamic **Frequency Buckets** (independent Doubly Linked Lists per frequency level) and an active `min_freq` water-level tracker.  
> **Master Anchor Problem:** LeetCode #460 (LFU Cache).  
> **Prerequisites:** LRU Cache ($O(1)$ removal and insertion), Dual Sentinels, Hash Maps.

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — LFU Cache (LeetCode 460)](https://youtu.be/bWX83xflK28)** — Complete visual breakdown of the frequency dictionary and DLL bucket management.
- 🎥 **[Techdose — LFU Cache Design & Implementation](https://youtu.be/mzqHlAW79RM)** — Architectural deep-dive on $O(1)$ frequency promotion and `min_freq` tracking.

---

## 🌍 1. Real-World Production Hook & Physical Metaphor

### Why LFU? (The Flaw in LRU)
While LRU (Least Recently Used) is popular, it suffers from **Cache Pollution**:
- Suppose your database caches 1,000 frequently queried user profiles.
- Suddenly, a backup script performs a one-off sequential scan of 10,000 ancient invoice records.
- In an **LRU Cache**, that single one-off scan evicts **all 1,000 hot user profiles**, leaving the cache filled with invoices that will never be requested again!
- In an **LFU Cache**, an item's access count acts as an **armor shield**. A user profile with frequency 500 will never be evicted by a one-off scan with frequency 1.

---

### Physical Metaphor: The Gym Dumbbell Repetition Bins
Imagine a fitness gym with a strict equipment limit of **3 dumbbells** (capacity = 3):

```text
Title: The Gym Dumbbell Repetition Bins Metaphor

Bin [Freq = 1]:  [ Dumbbell A ]
Bin [Freq = 2]:  [ Dumbbell C ] <───► [ Dumbbell B ]
                  (Most Recent)       (Least Recent)
Bin [Freq = 3]:  (Empty)
```

1. **Using Equipment (`get` or updating existing `put`):**
   - You pick up **Dumbbell B** from **Bin 2**.
   - You just lifted it again! Its count increases to **3**.
   - It is immediately removed from **Bin 2** and placed at the front of **Bin 3**.
   - What if **Bin 2** was the lowest active bin in the gym and is now empty? The lowest active bin (`min_freq`) automatically moves up to **3**!
2. **Bringing in New Equipment (`put` at full capacity):**
   - You want to bring in a brand new **Dumbbell D**.
   - The gym is full. Who gets thrown out?
   - You walk straight to the **lowest active bin** (`min_freq = 1`).
   - If there are multiple dumbbells in that bin, you throw out the one sitting at the very back (**Least Recently Used tie-breaker**)!
   - You place new **Dumbbell D** into **Bin 1** (initial frequency = 1).
   - The lowest active bin (`min_freq`) is reset to **1**!

---

## 🔑 2. The Architectural Triad: Fusing 3 Systems in $O(1)$

To achieve strict $O(1)$ runtime without scanning frequencies, we maintain **three coordinated structures**:

```text
Title: The LFU Cache 3-Way Composite Architecture

1. key_to_node: dict[int, Node]
   Maps: key ──► Node(key, val, freq)

2. freq_to_dll: dict[int, DoublyLinkedList]
   Maps: frequency ──► Dedicated Doubly Linked List with [head] and [tail] sentinels

3. min_freq: int
   Integer tracking the current lowest frequency in the entire cache.
```

### Why `min_freq` Never Requires a Linear Search!
- When a new item is added: its frequency is always **1**. Therefore, `min_freq` is unconditionally set to **1**!
- When an existing item is accessed: its frequency increases from $F$ to $F + 1$.
  - It moves from `freq_to_dll[F]` to `freq_to_dll[F+1]`.
  - If `freq_to_dll[F]` becomes empty, AND $F == \text{min\_freq}$, then `min_freq` simply increments: `min_freq += 1`!
- Therefore, finding the eviction candidate is always instantaneous: `freq_to_dll[min_freq].tail.prev`!

---

## 🏗️ 3. The Reusable Doubly Linked List Class

Rather than managing dozens of manual pointer wires inside the cache, standard SDE clean code encapsulates a small, reusable `DoublyLinkedList` helper class:

```python
class Node:
    def __init__(self, key: int = 0, val: int = 0):
        self.key = key
        self.val = val
        self.freq = 1
        self.prev: Node | None = None
        self.next: Node | None = None

class DoublyLinkedList:
    def __init__(self):
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def insert_at_head(self, node: Node) -> None:
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
        self.size += 1

    def remove(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1

    def remove_tail(self) -> Node | None:
        """Evicts the least recently used node in this frequency tier."""
        if self.size == 0:
            return None
        lru_node = self.tail.prev
        self.remove(lru_node)
        return lru_node
```

---

## ⚡ 4. The 2 Core Workflows

### 1. The Frequency Promotion Dance: `_update_freq(node)`
Whenever a key is accessed (`get`) or updated (`put`):
1. Remove `node` from `freq_to_dll[node.freq]`.
2. If `freq_to_dll[node.freq].size == 0` and `node.freq == self.min_freq`:
   - `self.min_freq += 1`
3. Increment `node.freq += 1`.
4. Insert `node` at head of `freq_to_dll[node.freq]`.

### 2. `put(key, value)` Logic:
1. **Edge case:** `if self.capacity == 0: return`
2. **If key exists:**
   - Update `node.val = value`.
   - Call `_update_freq(node)`.
3. **If key is new:**
   - If `len(self.key_to_node) == self.capacity`:
     - Evict victim: `evicted = self.freq_to_dll[self.min_freq].remove_tail()`.
     - Delete from map: `del self.key_to_node[evicted.key]`.
   - Allocate new `Node(key, value)`.
   - Insert into `self.freq_to_dll[1]`.
   - Record in map: `self.key_to_node[key] = new_node`.
   - Reset: `self.min_freq = 1`.

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Common Traps in LFU Cache Implementation

1. The Capacity Zero Trap:
   - Mistake: Omitting `if self.capacity == 0: return` at the top of put().
   - Why it fails: LeetCode specifically tests capacity = 0. Attempting to insert into a 0-capacity cache attempts to evict from an empty DLL, crashing with AttributeError on None.prev.
   - Rule: Always guard `if self.capacity <= 0: return`.

2. The min_freq Desynchronization Trap:
   - Mistake: Forgetting to increment `self.min_freq += 1` when the last node in the min_freq tier moves to min_freq + 1.
   - Why it fails: Leaves min_freq pointing to an empty DLL bucket. When eviction triggers, it tries to evict from an empty bucket.
   - Rule: Whenever `freq_to_dll[old_freq].size == 0 and old_freq == self.min_freq`, advance `self.min_freq += 1`.

3. Overwriting Existing Key Resets min_freq (FALSE ASSUMPTION):
   - Mistake: Setting self.min_freq = 1 when updating an EXISTING key.
   - Why it fails: An existing key's frequency INCREASES; it does not become 1. Only brand-new keys enter at frequency 1.
   - Rule: `self.min_freq = 1` occurs strictly when inserting a BRAND NEW key.

4. The Node Key Deletion Blindspot:
   - Mistake: DLL node storing only val without key.
   - Why it fails: When remove_tail() evicts a node, you must know its key to execute `del self.key_to_node[node.key]`.
   - Rule: Every Node MUST store both its key and its value.

5. The Field Mutation Target Mismatch (node.key = value vs node.val = value):
   - Mistake: When updating an existing key in put(), assigning to node.key instead of node.val.
   - Why it fails: Leaves node.val untouched (returning stale data on get()) and corrupts node.key so future reverse hash map lookup on eviction fails.
   - Rule: node.key is the immutable lookup anchor; node.val is the mutable data payload.

6. The Manual Counter Drift vs True Hash Map Size:
   - Mistake: Incrementing a manual item counter upon new insertion but forgetting to decrement it upon eviction.
   - Why it fails: Total nodes counter drifts higher than actual capacity (e.g., reaching 3 in a capacity-2 cache).
   - Rule: Either decrement the counter on eviction (self.current_len -= 1) or directly use O(1) len(self.key_to_node).
```
