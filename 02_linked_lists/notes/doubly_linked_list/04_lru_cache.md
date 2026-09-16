# ⚡ Doubly Linked List — LRU Cache (LeetCode #146)

> **Core Identity:** The ultimate classic composite data structure. Fuses a **Hash Map** ($O(1)$ key lookup) with a **Doubly Linked List** ($O(1)$ node eviction and re-insertion) to guarantee strict $O(1)$ operations for both `get(key)` and `put(key, value)`.  
> **Master Anchor Problem:** LeetCode #146 (LRU Cache).  
> **Prerequisites:** Doubly Linked List Node Anatomy, Hash Map lookup, Dual Dummy Sentinels.

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — LRU Cache (LeetCode 146)](https://youtu.be/7ABFKPK2hD4)** — Complete breakdown of the Hash Map + Doubly Linked List integration.
- 🎥 **[take U forward (Striver) — LRU Cache Implementation](https://youtu.be/z9bJUPxzFOw)** — Step-by-step memory pointer management and sentinel boundary safety.

---

## 🌍 1. Real-World Production Hook & Physical Metaphor

### Production Software Reality
In high-performance systems, RAM is expensive and limited:
- **Operating Systems:** Virtual memory page replacement (swapping unused memory pages to SSD).
- **Web Browsers:** Caching decoded image textures and rendered DOM trees.
- **Backend Databases & Redis:** Keeping frequently queried records in fast memory while evicting stale data.

### Physical Metaphor: The Desk Reading Pile
Imagine your desk has space for only **3 books** (capacity = 3):

```text
Title: The Desk Reading Pile Metaphor

[ Most Recently Used (Top) ]
        [ Book C ]  <── Read 1 min ago
        [ Book B ]  <── Read 1 hour ago
        [ Book A ]  <── Read 3 days ago
[ Least Recently Used (Bottom) ]
```

1. **Reading a Book (`get`):**
   - You want to read **Book B**.
   - You pull Book B out from the middle of the stack and place it on the very **TOP** of the pile.
   - Now Book B is the **Most Recently Used (MRU)**!
2. **Adding a New Book (`put`):**
   - You buy a new **Book D**.
   - Your desk is full (already 3 books).
   - You look at the very **BOTTOM** of the stack: **Book A** is the oldest, dustiest book (**Least Recently Used - LRU**).
   - You throw Book A into the recycling bin, and place Book D on the very **TOP**.
3. **The Quick Index (Hash Map):**
   - Instead of scanning through the pile with your hands to find where a book is, you have a **wall sticky index** (Hash Map) that tells you the exact physical memory pointer of each book instantly!

---

## 🔑 2. Why Neither Structure Can Work Alone

| Data Structure Alone | Search Time (`get`) | Eviction / Reordering Time (`put`) | Why It Fails Alone |
| :--- | :--- | :--- | :--- |
| **Hash Map / Dict Alone** | $O(1)$ via hashing | $O(N)$ | A hash map has no concept of chronological order. Finding the oldest item requires scanning all entries in $O(N)$ time. |
| **Array / Dynamic List** | $O(N)$ lookup | $O(N)$ | Removing a middle item or shifting the tail requires sliding elements in memory ($O(N)$ overhead). |
| **Singly Linked List** | $O(N)$ lookup | $O(N)$ | Removing a node requires knowing its predecessor, requiring an $O(N)$ scan from the head. |
| **Doubly Linked List Alone** | $O(N)$ lookup | $O(1)$ | Evicting or moving a known node is $O(1)$, but finding where a key lives requires walking from head to tail ($O(N)$). |
| **🌟 Hash Map + Doubly Linked List** | **$O(1)$** | **$O(1)$** | **The Hash Map provides instant $O(1)$ node location; the Doubly Linked List provides instant $O(1)$ extraction and front insertion.** |

---

## 🏗️ 3. Dual Sentinel Topology & Node Anatomy

### The Dual Sentinel Armor
To eliminate null pointer checks (`if curr.prev is None`), we anchor our Doubly Linked List with two permanently wired dummy sentinel nodes:
- `head` = Dummy MRU Sentinel (Left Boundary).
- `tail` = Dummy LRU Sentinel (Right Boundary).

```text
Title: Doubly Linked List Dual Sentinel Layout

[ head (Dummy MRU) ] <═════> [ Node 1 ] <═════> [ Node 2 ] <═════> [ tail (Dummy LRU) ]
                               ▲                                       ▲
                               │                                       │
                      Most Recently Used                      Least Recently Used
                   (insert immediately here)                 (evict tail.prev here!)
```

### Why the Node MUST Store Both Key AND Value!
```python
class Node:
    def __init__(self, key: int, val: int):
        self.key = key  # ⚠️ CRITICAL: Needed for hash map eviction!
        self.val = val
        self.prev: Node | None = None
        self.next: Node | None = None
```
**The Eviction Blindspot:**
- When the cache is full and we evict the oldest node (`lru_node = self.tail.prev`), we remove it from the linked list.
- But we also MUST delete its entry from our hash map: `del self.cache[lru_node.key]`.
- If the node only stored `val`, the cache would have no way to know which dictionary key maps to this node, forcing an $O(N)$ reverse search!

---

## ⚡ 4. The Two Atomic Helper Operations

Every high-level operation (`get` and `put`) is composed of just **two elementary pointer operations**:

```python
# Atomic Helper 1: Extract a node from its current position in O(1)
def _remove(self, node: Node) -> None:
    p = node.prev
    n = node.next
    p.next = n
    n.prev = p

# Atomic Helper 2: Insert a node right after head (make it MRU) in O(1)
def _insert_at_head(self, node: Node) -> None:
    node.prev = self.head
    node.next = self.head.next
    self.head.next.prev = node
    self.head.next = node
```

### High-Level Workflows:
1. **`get(key)`:**
   - If `key not in cache`: return `-1`.
   - If `key in cache`:
     - `node = cache[key]`
     - Refresh usage: `_remove(node)` followed by `_insert_at_head(node)`.
     - Return `node.val`.

2. **`put(key, value)`:**
   - If `key in cache`:
     - `node = cache[key]`
     - Update value: `node.val = value`.
     - Refresh usage: `_remove(node)` followed by `_insert_at_head(node)`.
   - If `key not in cache`:
     - If `len(cache) == capacity`:
       - Identify victim: `lru = self.tail.prev`.
       - Evict from list: `_remove(lru)`.
       - Evict from map: `del self.cache[lru.key]`.
     - Allocate new node: `new_node = Node(key, value)`.
     - Insert into list: `_insert_at_head(new_node)`.
     - Record in map: `self.cache[key] = new_node`.

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Common Traps in LRU Cache Implementation

1. The Reverse Key Deletion Blindspot:
   - Mistake: Defining Node with only (val), omitting (key).
   - Why it fails: When evicting self.tail.prev at full capacity, you cannot do `del self.cache[???]` without knowing the key.
   - Rule: Always store BOTH key and val on the Doubly Linked Node.

2. Updating without Refreshing Order:
   - Mistake: When `put(key, val)` is called for an existing key, simply mutating `node.val = val` without moving it to the head.
   - Why it fails: Modifying a key counts as an active "use"! It must be promoted to MRU, otherwise it will prematurely be evicted as if it were stale.
   - Rule: Any access (get or put overwrite) MUST promote the node to the head.

3. Evicting Before List Removal or Desynchronizing Map and DLL:
   - Mistake: Deleting from cache before extracting from DLL, or forgetting one of the two removals.
   - Why it fails: Leaves dangling pointers in the DLL or stale keys in the map, causing desynchronization crashes.
   - Rule: Always execute both deletions together: `_remove(lru)` AND `del self.cache[lru.key]`.

4. Wire Crossing in _insert_at_head:
   - Mistake: Doing `self.head.next = node` before setting `node.next = self.head.next`.
   - Why it fails: Overwrites self.head.next, losing the reference to the former first node!
   - Rule: Always wire the new node's outgoing links first (`node.prev = head`, `node.next = head.next`) before mutating head's and old_first's incoming links.

5. The Sentinel Guard Truthiness Trap:
   - Mistake: Writing defensive checks like `if not next or next.prev: raise` inside `_remove`.
   - Why it fails: In a valid DLL, `next.prev` points back to `node` and is always truthy, triggering the exception. With permanently anchored dummy sentinels, `node.prev` and `node.next` are mathematically guaranteed to exist for all valid data nodes.
   - Rule: Trust the dummy sentinels! `_remove` requires only 4 pointer reassignments with zero conditional checks.
```
