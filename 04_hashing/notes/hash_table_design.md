# 🧮 Hash Table Design Master Cheat Sheet — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any Hash Table or Hash Set design prompt, identify the exact collision resolution archetype, state its bucket invariant and "way", and execute the clean $\mathcal{O}(1)$ average implementation from memory.

---

## 🧠 1. Core Mental Paradigm of the Domain

A hash table maps arbitrary keys into fixed-size storage arrays using deterministic mathematics rather than sequential pointer chains:

- **The Hotel Pigeonholes with Overflow Clips (Separate Chaining):**
  Imagine a hotel lobby with a matrix of pigeonhole mailboxes numbered $0$ to $\text{Cap} - 1$. Each mailbox contains a small ring clip. When a keycard arrives for slot #42, the clerk clips it to the ring inside mailbox #42. If two guests produce slot #42 (**Collision**), both keycards hang on the same ring clip. Looking up a keycard requires checking only the few cards on that single ring, not the entire hotel.
- **The Prime Modulo Shield:**
  Choosing a prime number for capacity (e.g. $1009$ or $2069$) distributes keys uniformly across all buckets, breaking up arithmetic patterns and step-size clusters in raw input data.
- **The Three Core Invariants:**
  1. *Determinism:* `hash(K)` must ALWAYS produce the identical integer for identical keys during the program lifecycle.
  2. *Bucket Confinement:* Every operation (`get`, `put`, `remove`) resolves to exactly one bucket: `idx = hash(key) % capacity`.
  3. *Key Uniqueness:* A hash map cannot hold duplicate keys; writing an existing key MUST overwrite its value in-place.

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Operation | Formal Name | What It Does | Complexity Target | Python Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| **Hash Compress** | `hash_idx(key)` | Maps key to bucket index | $\mathcal{O}(1)$ strict | `key % self.capacity` |
| **Bucket Upsert** | `put(key, val)` | Updates or inserts `(key, val)` | $\mathcal{O}(1)$ avg, $\mathcal{O}(N)$ worst | `self.buckets[idx].append(...)` |
| **Bucket Lookup** | `get(key)` | Resolves value or returns $-1$ | $\mathcal{O}(1)$ avg, $\mathcal{O}(N)$ worst | `for k, v in bucket: if k == key: ...` |
| **Bucket Delete** | `remove(key)` | Excises key pair from bucket | $\mathcal{O}(1)$ avg, $\mathcal{O}(N)$ worst | `del bucket[i]` |
| **Capacity Sizing**| `__init__(cap)` | Allocates bucket arrays | $\mathcal{O}(\text{Cap})$ time & space | `[[] for _ in range(self.cap)]` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: Hash Table Design Archetype Progression Curve
========================================================================================
Complexity
   ▲
   │                                              [Archetype 2: Design HashMap]
   │                                            Key-Value Overwrite & Pair Splicing
   │                                                       (LC #706 🟢 Accepted)
   │                                                              ▲
   │       [Archetype 1: Design HashSet]                          │
   │       Boolean Membership & Value Deduplication               │
   │                     (LC #705 ⏳)                             │
   │                          ▲                                   │
   └──────────────────────────┴───────────────────────────────────┴─────────────────────►
                            Phase 1                             Phase 2
                         Gentle Slope                           Moderate
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Design HashSet (LC #705 ⏳):** Core bucket mechanics. Enforces membership existence checking, duplicate rejection, and excision from bucket arrays.
2. **Phase 2: Design HashMap ([LC #706](../code/hash_table_design/01_lc706_design_hashmap.py) 🟢 Accepted):** Key-Value coordination. Requires managing paired tuples `(key, val)`, in-place value updating when keys collide, and handling non-existent lookups returning $-1$.

---

## 🧭 4. 30-Second Decision Tree

```text
Title: Hash Table Design 30-Second Archetype Decision Tree
========================================================================================
[ Problem Asks to Implement Hash Set or Hash Map Without Built-in Containers ]
│
├── 1. Involves STORING KEYS ONLY without associated values (Existence Testing)?
│   └── ➔ [ARCHETYPE 1: DESIGN HASHSET]
│       └── Anchor: LC #705 (Design HashSet ⏳)
│       └── Invariant: Bucket is a list of keys; append if absent; remove if present
│
└── 2. Involves PAIRING KEYS TO VALUES with in-place overwriting and -1 defaults?
    └── ➔ [ARCHETYPE 2: DESIGN HASHMAP]
        └── Anchor: LC #706 (Design HashMap ⏳)
        └── Invariant: Bucket is a list of [key, val] pairs; scan bucket to update or append
========================================================================================
```

---

## ⚡ 5. Archetype Matrix

| Archetype | Trigger Keywords | Core Invariant & Mechanism | Bucket Primitive | Anchor Problems |
| :--- | :--- | :--- | :--- | :--- |
| **1: Design HashSet** | "Design hash set", "contains", "add and remove without dict" | Modulo index; check `key in bucket` before append; remove via value deletion | `list[int]` per bucket | LC #705 ⏳ |
| **2: Design HashMap** | "Design hash map", "put and get", "return -1 if missing" | Modulo index; iterate bucket `(k, v)`; overwrite if found, append if absent | `list[list[int]]` `[k, v]` | LC #706 ⏳ |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### 1. The Prime Modulo Distribution Formula
1. **The Invariant Sentence:** Compressing a large integer key into a small bucket index requires modulo arithmetic using a prime table size to avoid periodic collision harmonics.
2. **The Equation:**
   $$\text{index} = (\text{key} \pmod{\text{CAPACITY}} + \text{CAPACITY}) \pmod{\text{CAPACITY}}$$
   *(Note: Choosing $\text{CAPACITY} = 1009$ or $2069$ yields uniform distribution for typical interview inputs $10^6$.)*

### 2. The Overwrite-or-Append Invariant (HashMap Put)
1. **The Invariant Sentence:** If the key already exists inside the resolved bucket, its value must be mutated in-place; only if the key is absent after a complete bucket scan is a new pair appended.
2. **The Update Sequence:**
   $$\text{for } i, (k, v) \text{ in enumerate(bucket): if } k == \text{key}: \text{bucket}[i][1] = \text{val}; \text{return}$$
   $$\text{bucket.append}([key, val])$$

### 3. The Safe Removal Invariant
1. **The Invariant Sentence:** Deleting a non-existent key must execute as a silent no-op without raising exceptions.
2. **The Removal Sequence:**
   $$\text{for } i, (k, v) \text{ in enumerate(bucket): if } k == \text{key}: \text{del bucket}[i]; \text{return}$$

---

## 🐍 7. Code Templates

### Template 1: Design HashMap Skeleton (Separate Chaining)
```python
class MyHashMapTemplate:
    def __init__(self):
        self.cap = 1009  # Prime capacity minimizes collisions
        self.buckets: list[list[list[int]]] = [[] for _ in range(self.cap)]

    def _hash(self, key: int) -> int:
        return key % self.cap

    def put(self, key: int, value: int) -> None:
        bucket = self.buckets[self._hash(key)]
        for item in bucket:
            if item[0] == key:
                item[1] = value  # In-place update
                return
        bucket.append([key, value])  # Insert new pair

    def get(self, key: int) -> int:
        bucket = self.buckets[self._hash(key)]
        for item in bucket:
            if item[0] == key:
                return item[1]
        return -1  # Default not found

    def remove(self, key: int) -> None:
        bucket = self.buckets[self._hash(key)]
        for i, item in enumerate(bucket):
            if item[0] == key:
                del bucket[i]
                return
```

---

## 🔬 8. Python Memory Reality

```text
Title: Separate Chaining vs CPython Open Addressing Architecture
========================================================================================
1. Separate Chaining (Our Interview Architecture):
   - Table is an array of pointers to independent lists:
     [ Bucket 0 ] ──► [ [k1, v1] ] ──► [ [k2, v2] ] (Heap allocated)
     [ Bucket 1 ] ──► None
     [ Bucket 2 ] ──► [ [k3, v3] ]
   - Simple, robust, never fills up; degrades to O(N) only if all keys hash to 1 bucket.

2. CPython Built-in Dict (Open Addressing with Perturbation):
   - Python does NOT use separate chaining! It uses Open Addressing.
   - When a collision occurs, CPython searches for another free slot in the table:
     probe = (5 * probe + 1 + perturb) & mask
   - All entries live in one contiguous array, achieving maximum CPU cache locality.
========================================================================================
```

---

## ⚠️ 9. Trap Archive

### 1. The Duplicate Append Glitch (Missing Overwrite)
- **Mistake:** Writing `bucket.append([key, value])` without scanning the bucket for an existing key.
- **Why It Fails:** Creates duplicate entries for the same key. When `get()` runs, it may return a stale older value, or `remove()` may only delete one instance, corrupting state.
- **10-Second Recall Fix:** Always loop through `bucket` first; update and `return` immediately if found; append only after the loop finishes.

### 2. Modulo Non-Prime Clustering
- **Mistake:** Choosing an even capacity like `1000` or a power of two `1024`.
- **Why It Fails:** If keys share common divisors (e.g. all even numbers or multiples of 10), they all hash to a tiny fraction of the buckets, causing massive collision chains.
- **10-Second Recall Fix:** Always pick a prime number: `1009`, `2069`, or `10007`.

### 3. Modifying Bucket While Iterating with `for item in bucket:`
- **Mistake:** Writing `for item in bucket: if item[0] == key: bucket.remove(item)`.
- **Why It Fails:** In Python, removing an item from a list while iterating shifts subsequent indices, skipping the next element.
- **10-Second Recall Fix:** Use `for i, item in enumerate(bucket):` and `del bucket[i]; return`.

### 4. Negative Key Modulo Bug
- **Mistake:** In languages like C/Java, `(-5) % 1009` yields `-5`, crashing array indexing.
- **Why It Fails:** While Python's `%` always yields non-negative numbers, cross-language interview code must guard against negative remainders.
- **10-Second Recall Fix:** Ensure positive index: `(key % cap + cap) % cap`.

---

## 📚 10. Domain Problem Library

| # | Problem | LeetCode ID | Workspace Source File | Archetype | 1-Line Mental Model & Key Trap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Design HashMap** | LC #706 ⏳ | `code/hash_table_design/01_lc706_design_hashmap.py` ⏳ | Archetype 2: HashMap | Separate chaining with prime capacity `1009`; scan to update; append if absent. |
| **02** | **Design HashSet** | LC #705 ⏳ | `code/hash_table_design/02_lc705_design_hashset.py` ⏳ | Archetype 1: HashSet | Separate chaining holding raw keys; deduplicate before appending; silent remove. |

---

## 📎 11. Variation Notes Directory

- 📘 **[Hash Functions & Modulo Arithmetic](hash_table_design/01_hash_functions_and_modulo.md):** Determinism, the avalanche effect, and prime capacity selection.
- 📗 **[Separate Chaining & Collision Resolution](hash_table_design/02_separate_chaining_collision.md):** Bucket linked lists, load factor math, and collision probing contrasts.
