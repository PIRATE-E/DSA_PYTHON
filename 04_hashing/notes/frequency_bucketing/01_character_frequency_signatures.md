# 🔤 Character Frequency Signatures & Anagram Grouping

> **Core Identity:** Standardizing words into immutable frequency fingerprints so that permutations of the same letters automatically group into the same hash bucket.  
> **Master Anchor Problems:** LeetCode #242 (Valid Anagram), LeetCode #49 (Group Anagrams).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Group Anagrams (LeetCode 49)](https://youtu.be/vzdNOK2oQ2E)** — Character count arrays vs sorted string keys.
- 🎥 **[NeetCode — Valid Anagram (LeetCode 242)](https://youtu.be/9UtInBqnCgA)** — Hash map vs fixed-size integer array.

---

## 🌍 1. Physical Metaphor: The Standardized Barcode

Imagine sorting thousands of letters in an international post office:
- Words like `"eat"`, `"tea"`, and `"ate"` contain the exact same letters in different orders.
- Instead of comparing every word against every other word ($\mathcal{O}(N^2)$), a scanner counts the letters and stamps each envelope with a **Standardized Barcode (Tuple Key)**:
  `Barcode = (a:1, e:1, t:1, all others: 0)`
- All three envelopes have identical barcodes and are placed into the exact same pigeonhole labeled with that barcode (**`defaultdict(list)`**).

---

## ⚡ 2. The Mutability Invariant: Why Lists Fail as Keys

In Python, dictionaries require keys to implement `__hash__()` and `__eq__()`.
- A Python `list` is mutable in-place. If a list were allowed as a key, calling `list.append(x)` would mutate its contents while leaving it trapped at its old hash bucket index!
- Python enforces this safety boundary by setting `list.__hash__ = None`, throwing `TypeError: unhashable type: 'list'`.
- To use a 26-character count array as a dictionary key, you **must cast it to an immutable tuple**:
  $$\text{key} = \text{tuple}(\text{count})$$

---

## 👁️ 3. Visual Model: Group Anagrams Hash Map

```text
Title: Anagram Fingerprint Hash Map Layout
========================================================================================
Input: ["eat", "tea", "tan", "ate", "nat", "bat"]

Barcode 1: (a:1, e:1, t:1, ...) ──► [ "eat", "tea", "ate" ]
Barcode 2: (a:1, n:1, t:1, ...) ──► [ "tan", "nat" ]
Barcode 3: (a:1, b:1, t:1, ...) ──► [ "bat" ]

Result: [ ["eat", "tea", "ate"], ["tan", "nat"], ["bat"] ]
========================================================================================
```

---

## ⚠️ 4. Learner Pitfall Archive & Failure Log

```text
Title: Traps in Anagram Signatures

1. Using list Directly as Dict Key:
   - Mistake: `groups[count].append(word)` where count = [0] * 26.
   - Why it fails: Python crashes with TypeError: unhashable type: 'list'.
   - Correct: `groups[tuple(count)].append(word)`.

2. Inefficient String Sorting:
   - Mistake: Using `"".join(sorted(word))` as key for words of length K.
   - Why it fails: Sorting costs O(K log K) time and allocates a new string. For long strings, count tuple O(K) is much faster.
   - Correct: Use 26-int tuple for lowercase alphabetic inputs.
```
