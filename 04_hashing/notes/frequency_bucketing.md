# 🧮 Frequency Bucketing Master Cheat Sheet — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any Anagram or Frequency Ranking prompt, identify the canonical compression key (character tuple vs reverse bucket array), state the signature invariant, and execute the optimal $\mathcal{O}(N \cdot K)$ implementation from memory.

---

## 🧠 1. Core Mental Paradigm of the Domain

Frequency bucketing compresses unstructured strings or arrays into standardized, immutable fingerprints (**Signatures**), allowing disparate elements that share identical patterns to be grouped into the same hash bucket:

- **The Barcode / Fingerprint Metaphor:**
  Imagine sorting thousands of mixed packages in a warehouse. Reading every letter in every package description is slow and error-prone. Instead, you stamp each package with a standardized **Barcode (Character Frequency Tuple)**. Two words like `"eat"` and `"tea"` have different letter orders, but their barcodes are identical: `(a:1, e:1, t:1)`. You slide both packages into the warehouse shelf labeled with that exact barcode (**`defaultdict(list)`**).
- **The Reverse Bucket Array Metaphor (Top K Elements in $\mathcal{O}(N)$):**
  Instead of sorting elements by frequency ($\mathcal{O}(N \log N)$) or pushing to a heap ($\mathcal{O}(N \log K)$), create an array of buckets where the **index represents the frequency count** ($0$ to $N$). If number `3` appears $5$ times, place `3` in `bucket[5]`. Scanning the buckets backward from $N$ down to $0$ retrieves the top $K$ most frequent numbers in strict linear $\mathcal{O}(N)$ time!

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Operation | Formal Name | What It Does | Complexity Target | Python Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| **Count Array** | `char_count(s)` | Builds 26-int frequency array | $\mathcal{O}(K)$ time & space | `[0] * 26; count[ord(c) - 97] += 1` |
| **Tuple Key** | `make_tuple(count)` | Converts list to hashable key | $\mathcal{O}(1)$ (fixed 26) | `tuple(count)` |
| **Sorted Key** | `sort_key(s)` | Lexicographic signature key | $\mathcal{O}(K \log K)$ time | `"".join(sorted(s))` |
| **Reverse Bucket** | `bucket_freq(counts)`| Maps frequency to numbers | $\mathcal{O}(N)$ time & space | `buckets[freq].append(num)` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: Frequency Bucketing Archetype Progression Curve
========================================================================================
Complexity
   ▲
   │                                              [Archetype 3: Top K Reverse Buckets]
   │                                            Bucket Array Selection in O(N)
   │                                                           (LC #347 ⏳)
   │                                                              ▲
   │                                [Archetype 2: Group Anagrams] │
   │                                Count Tuple Signatures        │
   │                                       (LC #49 ⏳)            │
   │                                            ▲                 │
   │       [Archetype 1: Valid Anagram]         │                 │
   │       Fixed 26-Char Frequency Match        │                 │
   │                     (LC #242 ⏳)           │                 │
   │                          ▲                 │                 │
   └──────────────────────────┴─────────────────┴─────────────────┴─────────────────────►
                            Phase 1           Phase 2           Phase 3
                          Gentle Slope        Moderate           Steep
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Valid Anagram (LC #242 ⏳):** Core character frequency matching. Demonstrates single 26-integer count array balance (+1 on string 1, -1 on string 2).
2. **Phase 2: Group Anagrams (LC #49 ⏳):** Categorical bucketing. Teaches why Python lists are unhashable and uses immutable 26-element tuples as dictionary grouping keys.
3. **Phase 3: Top K Reverse Buckets (LC #347 ⏳):** Frequency-to-element inversion. Bypasses $\mathcal{O}(N \log N)$ sorting and heap allocations by indexing an array by frequency ($0$ to $N$).

---

## 🧭 4. 30-Second Decision Tree

```text
Title: Frequency Bucketing 30-Second Archetype Decision Tree
========================================================================================
[ Problem Involves Character Frequencies, Grouping Anagrams, or Frequency Rankings ]
│
├── 1. Involves VERIFYING IF TWO STRINGS are exact anagrams of each other?
│   └── ➔ [ARCHETYPE 1: VALID ANAGRAM]
│       └── Anchor: LC #242 (Valid Anagram ⏳)
│       └── Invariant: Balance single 26-int array; all counts must end at zero
│
├── 2. Involves GROUPING MULTIPLE STRINGS that share identical letter frequencies?
│   └── ➔ [ARCHETYPE 2: CATEGORICAL GROUP ANAGRAMS]
│       └── Anchor: LC #49 (Group Anagrams ⏳)
│       └── Invariant: Convert 26-int count array to tuple(count) as dict key
│
└── 3. Involves FINDING THE K MOST FREQUENT elements in linear O(N) time?
    └── ➔ [ARCHETYPE 3: TOP K REVERSE BUCKETS]
        └── Anchor: LC #347 (Top K Frequent Elements ⏳)
        └── Invariant: Frequency map -> reverse bucket array buckets[freq] -> scan backward
========================================================================================
```

---

## ⚡ 5. Archetype Matrix

| Archetype | Trigger Keywords | Core Invariant & Mechanism | Dictionary Storage Key | Anchor Problems |
| :--- | :--- | :--- | :--- | :--- |
| **1: Valid Anagram** | "Valid anagram", "permutation of string" | 26-int array: increment for $S$, decrement for $T$; verify all zero | `char` $\to$ integer count | LC #242 ⏳ |
| **2: Group Anagrams** | "Group anagrams", "categorize words" | Map each word to `tuple(count)` in `defaultdict(list)`; return values | `tuple(int)` (length 26) | LC #49 ⏳ |
| **3: Top K Reverse** | "Top K frequent", "most common K elements" | Count frequencies; place numbers in `buckets[freq]`; walk backward | `freq` (0 to $N$) $\to$ list | LC #347 ⏳ |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### 1. The 26-Character Array Offset Formula
1. **The Invariant Sentence:** Lowercase English characters `a-z` map continuously to integer indices $0$ to $25$ via ASCII offset subtraction.
2. **The Offset Equation:**
   $$\text{index} = \text{ord}(c) - \text{ord}(\text{'a'})$$

### 2. The Canonical Grouping Tuple (LC #49)
1. **The Invariant Sentence:** A mutable list cannot serve as a dictionary key; casting the 26-element frequency count array to an immutable tuple creates an optimal $\mathcal{O}(K)$ hash key.
2. **The Signature Formulation:**
   $$\text{key} = \text{tuple}(\text{count}[0], \text{count}[1], \dots, \text{count}[25])$$
   $$\text{groups}[\text{key}].\text{append}(\text{word})$$

### 3. The Reverse Frequency Bucket Scan (LC #347)
1. **The Invariant Sentence:** The maximum possible frequency of any element in an array of length $N$ is $N$; therefore, an array of $N+1$ bucket lists indexed by frequency provides a linear $\mathcal{O}(N)$ sorting proxy.
2. **The Backward Collection Sequence:**
   $$\text{for freq in range}(N, 0, -1): \text{for num in buckets}[\text{freq}]: \text{result.append}(\text{num})$$
   $$\text{if len(result)} == K: \text{return result}$$

---

## 🐍 7. Code Templates

### Template 1: Group Anagrams (Count Tuple Signature)
```python
from collections import defaultdict

def group_anagrams_template(strs: list[str]) -> list[list[str]]:
    groups: dict[tuple[int, ...], list[str]] = defaultdict(list)

    for word in strs:
        count = [0] * 26
        for char in word:
            count[ord(char) - ord('a')] += 1
        # Convert mutable list to immutable hashable tuple
        groups[tuple(count)].append(word)

    return list(groups.values())
```

### Template 2: Top K Frequent Elements (Reverse Bucket Sort)
```python
from collections import Counter

def top_k_frequent_template(nums: list[int], k: int) -> list[int]:
    count = Counter(nums)
    # buckets[f] holds all numbers that appear exactly f times
    buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]

    for num, freq in count.items():
        buckets[freq].append(num)

    result: list[int] = []
    # Walk backward from highest possible frequency N down to 1
    for freq in range(len(nums), 0, -1):
        for num in buckets[freq]:
            result.append(num)
            if len(result) == k:
                return result
    return result
```

---

## 🔬 8. Python Memory Reality

```text
Title: Hash Key Mutability & Tuple Casting in CPython
========================================================================================
1. TypeError: unhashable type: 'list':
   - Python lists have __hash__ = None because they are mutable in-place.
   - If a list were allowed as a dict key, modifying list.append(x) would change its
     internal contents while leaving it trapped at its old hash bucket index!
   - Casting list -> tuple allocates a lightweight immutable struct that implements __hash__.

2. tuple(count) Hash Performance:
   - Python computes tuple hash by combining hash codes of all 26 integers:
     hash(tuple) = combined_mult(hash(x) for x in tuple)
   - For length 26, hashing takes ~30 nanoseconds, strictly faster than sorted(string)
     which incurs O(K log K) character string allocation and sorting.
========================================================================================
```

---

## ⚠️ 9. Trap Archive

### 1. Using Mutable List as Dictionary Key
- **Mistake:** Writing `groups[count].append(word)` where `count` is a `list`.
- **Why It Fails:** Python immediately raises `TypeError: unhashable type: 'list'`.
- **10-Second Recall Fix:** Always cast to tuple: `groups[tuple(count)].append(word)`.

### 2. Inefficient String Sorting as Anagram Signature
- **Mistake:** Using `"".join(sorted(word))` as the dictionary key for words of length $K$.
- **Why It Fails:** Sorting takes $\mathcal{O}(K \log K)$ time and allocates a new string in memory for every word. For large inputs, this degrades performance significantly compared to $\mathcal{O}(K)$ count tuples.
- **10-Second Recall Fix:** Use 26-element integer count tuple for lowercase ASCII words.

### 3. Sizing Reverse Buckets to Maximum Value Instead of Array Length
- **Mistake:** In Top K Frequent, creating `buckets = [[] for _ in range(max(nums))]`.
- **Why It Fails:** If `nums = [1, 10^9]`, allocating $10^9$ buckets crashes with `MemoryError`! The maximum possible *frequency* of any number is bounded by `len(nums)`, not the value itself.
- **10-Second Recall Fix:** Size buckets by array length: `[[] for _ in range(len(nums) + 1)]`.

### 4. Premature Termination in Top K Collection
- **Mistake:** Returning `buckets[N][:k]` assuming all top $K$ items share the highest frequency.
- **Why It Fails:** Top $K$ elements are often distributed across multiple frequency tiers (e.g. 1 item with frequency 3, 2 items with frequency 2).
- **10-Second Recall Fix:** Iterate through descending buckets, appending until `len(result) == k`.

---

## 📚 10. Domain Problem Library

| # | Problem | LeetCode ID | Workspace Source File | Archetype | 1-Line Mental Model & Key Trap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Valid Anagram** | LC #242 ⏳ | `code/frequency_bucketing/05_lc242_valid_anagram.py` ⏳ | Archetype 1: Valid Anagram | 26-int count balance; increment on $S$, decrement on $T$; verify all zero. |
| **02** | **Group Anagrams** | LC #49 ⏳ | `code/frequency_bucketing/06_lc49_group_anagrams.py` ⏳ | Archetype 2: Group Anagrams | Character frequency tuple `tuple(count)` as dict key in `defaultdict(list)`. |
| **03** | **Top K Frequent** | LC #347 ⏳ | `code/frequency_bucketing/07_lc347_top_k_frequent_elements.py` ⏳ | Archetype 3: Top K Reverse | Reverse bucket array indexed by frequency $0 \dots N$; scan backward in $\mathcal{O}(N)$. |

---

## 📎 11. Variation Notes Directory

- 📘 **[Character Signatures & Anagram Grouping](frequency_bucketing/01_character_frequency_signatures.md):** Count tuples, immutable key casting, and reverse frequency bucket sorting.
- 📗 **[Reverse Bucket Frequency Sort](frequency_bucketing/02_reverse_bucket_frequency_sort.md):** Inverting frequency to elements in linear O(N) time without heaps.
