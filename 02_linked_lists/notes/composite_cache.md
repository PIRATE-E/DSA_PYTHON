# 🧮 Composite Cache Master Cheat Sheet — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any Doubly Linked List or Composite Cache prompt, identify the exact archetype, state its invariant and "way", and execute the clean $\mathcal{O}(1)$ operational implementation from memory.

---

## 🧠 1. Core Mental Paradigm of the Domain

Doubly linked lists store bidirectional wires (`prev` and `next`), giving them the unique superpower of **$\mathcal{O}(1)$ arbitrary node excision** without predecessor scans:

- **The Desk Reading Pile Metaphor (LRU Cache):**
  Imagine a desk with space for only 3 books. When you read a book (`get`), you pull it from the pile and place it on the very top (**Most Recently Used / MRU**). When you buy a new book (`put`) and the desk is full, you look at the dustiest book at the bottom (**Least Recently Used / LRU**), discard it, and place the new book on top. A wall sticky index (**Hash Map**) maps each book's title to its exact physical memory address, enabling instant $\mathcal{O}(1)$ location.
- **The Gym Dumbbell Bins Metaphor (LFU Cache):**
  Dumbbells are organized into bins by usage count (Bin 1, Bin 2, Bin 3). Each time a dumbbell is lifted, it moves to the next higher frequency bin. If the gym reaches capacity, you walk directly to the lowest active bin (`min_freq`) and discard the dumbbell that has been resting there the longest (**LRU tie-breaker**).
- **The Highway Scenic Detour Metaphor (Flattening Multilevel List):**
  Driving along Main Highway 1 (`next`), Exit 2 features a downward detour ramp (`child`). The rule mandates taking the detour immediately. Upon reaching the end of the scenic detour, the road merges directly back into Exit 3 on the main highway, and the detour ramp is permanently dismantled (`child = None`).
- **The Cassette Tape Metaphor (Browser History):**
  Web pages are recorded along a magnetic tape with a movable read-head (`curr`). Moving back and forward rewinds or advances the tape within recorded limits. Visiting a new URL severs and discards all forward tape, anchoring the new page directly after `curr`.

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Operation | Formal Name | What It Does | Complexity Target | Python Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| **Excise Node** | `remove_node(node)` | Unlinks node from list in-place | $\mathcal{O}(1)$ time, $\mathcal{O}(1)$ space | `node.prev.next = node.next; node.next.prev = node.prev` |
| **Insert at Head** | `add_to_head(node)` | Splices node after dummy head | $\mathcal{O}(1)$ time, $\mathcal{O}(1)$ space | `node.next = head.next; node.prev = head; head.next.prev = node; head.next = node` |
| **Pop Tail** | `pop_tail()` | Evicts least recently used node | $\mathcal{O}(1)$ time, $\mathcal{O}(1)$ space | `lru = tail.prev; remove_node(lru); return lru` |
| **Hash Lookup** | `map_get(key)` | Resolves key to node pointer | $\mathcal{O}(1)$ time, $\mathcal{O}(1)$ space | `node = cache[key]` |
| **Step Jump** | `step(k)` | Traverses forward/backward | $\mathcal{O}(K)$ time, $\mathcal{O}(1)$ space | `while k and curr.next: curr = curr.next; k -= 1` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: Composite Cache & Doubly Linked List Progression Curve
========================================================================================
Complexity
   ▲
   │                                                     [Archetype 4: LFU Cache]
   │                                                 Dual Map + Dynamic DLL Buckets
   │                                                            (LC #460)
   │                                                                ▲
   │                                  [Archetype 3: LRU Cache]      │
   │                              Hash Map + Dual-Sentinel DLL      │
   │                                          (LC #146)             │
   │                                              ▲                 │
   │       [Archetype 2: Multilevel Detour]       │                 │
   │       In-Place Child Splicing & Flattening   │                 │
   │                     (LC #430)                │                 │
   │                         ▲                    │                 │
   │  [Archetype 1: Browser History]              │                 │
   │  Bidirectional State Machine                 │                 │
   │            (LC #1472)                        │                 │
   │                 ▲                            │                 │
   └─────────────────┴────────────────────────────┴─────────────────┴────────────────────►
                   Phase 1                      Phase 2           Phase 3         Phase 4
                 (Navigation)                  (Detour)            (LRU)           (LFU)
                 Gentle Slope                  Moderate            Steep           Boss
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Bidirectional Navigation (LC #1472):** Implements bounded back/forward pointer movements and forward-history severance without hash maps.
2. **Phase 2: Hierarchical Detour Splicing (LC #430):** Teaches multi-pointer coordination across vertical child sublists, merging detours in-place without auxiliary recursion stack overhead.
3. **Phase 3: Hash Map + Doubly Linked List LRU (LC #146):** Introduces dual sentinels (`head` and `tail`) to eliminate edge-case boundary checks and pairs them with dictionary lookups for strict $\mathcal{O}(1)$ eviction.
4. **Phase 4: Multi-Bucket Frequency LFU (LC #460):** Fuses three independent structures (node map, frequency-to-DLL bucket map, and a `min_freq` water-level scalar) to maintain an $\mathcal{O}(1)$ frequency hierarchy.

---

## 🧭 4. 30-Second Decision Tree

```text
Title: Composite Cache 30-Second Archetype Decision Tree
========================================================================================
[ Problem Prompt Involving Bidirectional Links, Cache Design, or Multi-Level Chains ]
│
├── 1. Involves BROWSER BACK/FORWARD NAVIGATION or TAPE REWINDING?
│   └── ➔ [ARCHETYPE 1: BIDIRECTIONAL STATE MACHINE]
│       └── Anchor: LC #1472 (Design Browser History)
│       └── Invariant: Step within boundaries; sever forward links on new visit
│
├── 2. Involves FLATTENING HIERARCHICAL CHILD BRANCHES into 1D LIST?
│   └── ➔ [ARCHETYPE 2: HIERARCHICAL DETOUR SPLICING]
│       └── Anchor: LC #430 (Flatten Multilevel Doubly Linked List)
│       └── Invariant: Find child tail, splice between curr and nxt, nullify child pointer
│
├── 3. Involves O(1) GET / PUT with LEAST RECENTLY USED EVICTION?
│   └── ➔ [ARCHETYPE 3: DUAL-SENTINEL LRU CACHE]
│       └── Anchor: LC #146 (LRU Cache)
│       └── Invariant: Hash map stores Node references; head=MRU, tail=LRU; store key in Node
│
└── 4. Involves O(1) GET / PUT with LEAST FREQUENTLY USED EVICTION?
    └── ➔ [ARCHETYPE 4: MULTI-BUCKET LFU CACHE]
        └── Anchor: LC #460 (LFU Cache)
        └── Invariant: freq_to_dll buckets + min_freq scalar; promote node on every access
========================================================================================
```

---

## ⚡ 5. Archetype Matrix

| Archetype | Trigger Keywords | Core Invariant & Mechanism | Dual Sentinels Needed? | Anchor Problems |
| :--- | :--- | :--- | :--- | :--- |
| **1: Browser Navigation** | "Browser history", "back and forward", "truncate future" | Bounded back/forward hopping; sever forward pointer on `visit` | Optional (single homepage anchor) | LC #1472 |
| **2: Detour Splicing** | "Flatten multilevel list", "child pointer", "depth first search" | Splice child list between `curr` and `curr.next`; nullify `curr.child` | No (in-place node rewiring) | LC #430 |
| **3: Dual-Sentinel LRU** | "LRU cache", "least recently used", "O(1) get and put" | Hash map + DLL; extract and move to head on access; pop tail on full | **Mandatory** (`head <-> tail`) | LC #146 |
| **4: Multi-Bucket LFU** | "LFU cache", "least frequently used", "tie-break with LRU" | `key_to_node` + `freq_to_dll` + `min_freq`; promote frequency bucket | **Mandatory** (per frequency DLL) | LC #460 |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### Archetype 1 — Browser Navigation State Machine (LC #1472)
1. **The Invariant Sentence:** Visiting a new URL severs all existing forward history and anchors the new node as the immediate successor of the active cursor.
2. **Forward Severance & Insertion:**
   $$\text{curr.next} = \text{new\_node}; \quad \text{new\_node.prev} = \text{curr}; \quad \text{curr} = \text{new\_node}$$
3. **Bounded Traversal:**
   $$\text{back}(k): \quad \text{while } k > 0 \text{ and curr.prev}: \text{curr} = \text{curr.prev}; \quad k -= 1$$

### Archetype 2 — Hierarchical Detour Splicing (LC #430)
1. **The Invariant Sentence:** Inserting the child subsegment between `curr` and `curr.next` requires finding the child's tail and wiring both ends bidirectionally before clearing the child pointer.
2. **The 4-Wire Splice Sequence:**
   $$\text{nxt} = \text{curr.next}; \quad \text{child} = \text{curr.child}$$
   $$\text{curr.next} = \text{child}; \quad \text{child.prev} = \text{curr}; \quad \text{curr.child} = \text{None}$$
   $$\text{child\_tail.next} = \text{nxt}; \quad \text{if nxt}: \text{nxt.prev} = \text{child\_tail}$$

### Archetype 3 — Dual-Sentinel LRU Cache (LC #146)
1. **The Invariant Sentence:** Any access (`get` or update) excises the node from its current position in $\mathcal{O}(1)$ and inserts it immediately after the dummy head as the Most Recently Used element.
2. **Atomic Node Excision:**
   $$\text{node.prev.next} = \text{node.next}; \quad \text{node.next.prev} = \text{node.prev}$$
3. **Atomic MRU Head Insertion:**
   $$\text{node.next} = \text{head.next}; \quad \text{node.prev} = \text{head}$$
   $$\text{head.next.prev} = \text{node}; \quad \text{head.next} = \text{node}$$
4. **Eviction Invariant:**
   $$\text{victim} = \text{tail.prev}; \quad \text{remove\_node}(\text{victim}); \quad \text{del cache}[\text{victim.key}]$$

### Archetype 4 — Multi-Bucket LFU Cache (LC #460)
1. **The Invariant Sentence:** Promoting a node from frequency bucket $F$ to $F + 1$ automatically increments `min_freq` if bucket $F$ becomes empty and represents the current minimum frequency.
2. **Frequency Promotion Dance:**
   $$\text{freq\_to\_dll}[F].\text{remove}(\text{node})$$
   $$\text{if } F == \text{min\_freq} \text{ and freq\_to\_dll}[F].\text{is\_empty}(): \quad \text{min\_freq} += 1$$
   $$\text{node.freq} += 1; \quad \text{freq\_to\_dll}[F + 1].\text{add\_to\_head}(\text{node})$$
3. **Capacity Eviction Dance:**
   $$\text{victim} = \text{freq\_to\_dll}[\text{min\_freq}].\text{pop\_tail}()$$
   $$\text{del key\_to\_node}[\text{victim.key}]$$

---

## 🐍 7. Code Templates

### Template 1: Browser Navigation State Machine (Archetype 1)
```python
class BrowserHistoryTemplate:
    def __init__(self, homepage: str):
        self.curr = DoublyNode(homepage)

    def visit(self, url: str) -> None:
        new_page = DoublyNode(url)
        self.curr.next = new_page
        new_page.prev = self.curr
        self.curr = new_page

    def back(self, steps: int) -> str:
        while steps > 0 and self.curr.prev:
            self.curr = self.curr.prev
            steps -= 1
        return self.curr.val
```

### Template 2: Multilevel Detour Splicer (Archetype 2)
```python
def flatten_multilevel_template(head: Node | None) -> Node | None:
    curr = head
    while curr:
        if curr.child:
            nxt = curr.next
            child_tail = curr.child
            while child_tail.next:
                child_tail = child_tail.next
            # 4-wire bridge splice
            curr.next = curr.child
            curr.child.prev = curr
            curr.child = None
            child_tail.next = nxt
            if nxt:
                nxt.prev = child_tail
        curr = curr.next
    return head
```

### Template 3: Dual-Sentinel LRU Cache (Archetype 3)
```python
class LRUCacheTemplate:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache: dict[int, Node] = {}
        self.head, self.tail = Node(), Node()
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_head(self, node: Node) -> None:
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node
```

### Template 4: LFU Cache Bucket Coordinator (Archetype 4)
```python
class LFUCacheTemplate:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.min_freq = 0
        self.key_to_node: dict[int, Node] = {}
        self.freq_to_dll: dict[int, DoublyLinkedList] = defaultdict(DoublyLinkedList)

    def _promote(self, node: Node) -> None:
        f = node.freq
        self.freq_to_dll[f].remove(node)
        if f == self.min_freq and self.freq_to_dll[f].size == 0:
            self.min_freq += 1
        node.freq += 1
        self.freq_to_dll[node.freq].add_to_head(node)
```

---

## 🔬 8. Python Memory Reality

```text
Title: CPython Doubly Linked Node Allocation & Sentinel Architecture
========================================================================================
1. Memory Footprint of Doubly Linked Node:
   - DoublyNode carries ob_refcnt, ob_type, key, val, prev*, next* (~56 to 64 bytes).
   - Higher memory footprint than singly node (~48B), justified by strict O(1) removal.

2. Cyclic Reference Dilemma:
   - Node A.next points to Node B; Node B.prev points to Node A.
   - Reference count for both nodes remains >= 1 even if the cache drops references!
   - CPython relies on cyclic GC generation sweeps to identify and collect these clusters.

3. Hash Map Holds Raw PyObject* Pointers:
   - dict[key] stores direct reference to Node heap object.
   - Calling self.cache[key] delivers node pointer in O(1) without hash table rehashing.
========================================================================================
```

---

## ⚠️ 9. Trap Archive

### 1. Half-Connected Pointer Mutation
- **Mistake:** Updating `node.prev.next = node.next` while omitting `node.next.prev = node.prev`.
- **Why It Fails:** Forward traversal behaves correctly, but any reverse traversal hits stale references or crashes with infinite loops.
- **10-Second Recall Fix:** Always mutate pointers in symmetric pairs: forward link and reverse link.

### 2. Omitting Key Attribute in Cache Node Definition
- **Mistake:** Defining `Node(val)` storing only value, omitting `self.key`.
- **Why It Fails:** When evicting `tail.prev`, the node is unlinked from the DLL, but the cache cannot determine which dictionary key to delete, requiring an $\mathcal{O}(N)$ scan.
- **10-Second Recall Fix:** Always store both: `self.key = key; self.val = val`.

### 3. Stale `min_freq` Water-Level Scalar in LFU
- **Mistake:** Forgetting to increment `min_freq` when the last node in the `min_freq` bucket is promoted.
- **Why It Fails:** The cache attempts eviction from `freq_to_dll[min_freq]`, which is empty, triggering an `AttributeError`.
- **10-Second Recall Fix:** If `node.freq == min_freq` and `freq_to_dll[min_freq].size == 0`, increment `self.min_freq += 1`.

### 4. Dangling `curr.child` Pointer After Detour Splice
- **Mistake:** Reconnecting `curr.next` and `child_tail.next` but leaving `curr.child` populated.
- **Why It Fails:** The resulting structure remains a tree-like multilevel graph; LeetCode judges fail validation tests due to lingering vertical links.
- **10-Second Recall Fix:** Immediately clear child reference: `curr.child = None`.

---

## 📚 10. Domain Problem Library

| # | Problem | LeetCode ID | Workspace Source File | Archetype | 1-Line Mental Model & Key Trap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Design Browser History** | LC #1472 | [`12_lc1472_design_browser_history.py`](../code/doubly_linked_list/12_lc1472_design_browser_history.py) | Archetype 1: Browser Navigation | Cassette tape navigation; bounded step clamping; sever forward links on `visit`. |
| **02** | **Flatten Multilevel List** | LC #430 | [`13_lc430_flatten_multilevel_doubly_linked_list.py`](../code/doubly_linked_list/13_lc430_flatten_multilevel_doubly_linked_list.py) | Archetype 2: Detour Splicing | Highway detour splicing: insert child sublist between `curr` and `next`; set `child = None`. |
| **03** | **LRU Cache** | LC #146 | [`14_lc146_lru_cache.py`](../code/doubly_linked_list/14_lc146_lru_cache.py) | Archetype 3: Dual-Sentinel Cache | Hash map $+$ doubly linked list; `head` MRU, `tail` LRU; store `key` in `Node` for eviction. |
| **04** | **LFU Cache** | LC #460 | [`15_lc460_lfu_cache.py`](../code/doubly_linked_list/15_lc460_lfu_cache.py) | Archetype 4: Frequency Buckets | `key_to_node` $+$ `freq_to_dll` $+$ `min_freq`; $\mathcal{O}(1)$ promotion and eviction tie-breaker. |

---

## 📎 11. Variation Notes Directory

- 📘 **[Doubly Linked List Invariants](doubly_linked_list/01_doubly_invariants.md):** Deep breakdown of bidirectional pointers, dual sentinels, and $\mathcal{O}(1)$ node excision.
- 📗 **[Design Browser History](doubly_linked_list/02_design_browser_history.md):** State machine navigation, bounded step loops, and forward history truncation.
- 📕 **[Flatten Multilevel Doubly Linked List](doubly_linked_list/03_flatten_multilevel_doubly_linked_list.md):** Hierarchical detour splicing, in-place child reconnection, and child pointer nullification.
- 📙 **[LRU Cache (Least Recently Used)](doubly_linked_list/04_lru_cache.md):** Architectural fusion of Hash Map and Doubly Linked List, desk reading pile metaphor, and atomic helper operations.
- 👑 **[LFU Cache (Least Frequently Used)](doubly_linked_list/05_lfu_cache.md):** The Topic 2 Boss; gym dumbbell bins metaphor, frequency-to-DLL coordination, and `min_freq` promotion.
