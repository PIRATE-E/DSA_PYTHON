# ⛓️ Separate Chaining & Collision Resolution

> **Core Identity:** Resolving bucket index collisions by maintaining a collection of linked elements within each table slot, enabling $\mathcal{O}(1)$ average operations even when multiple keys collide.  
> **Master Anchor Problems:** [LeetCode #706 (Design HashMap)](../../code/hash_table_design/01_lc706_design_hashmap.py) 🟢 Accepted, LeetCode #705 (Design HashSet) ⏳ Planned.

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Design HashMap (LeetCode 706)](https://youtu.be/cNWsgbKwwoU)** — Complete walkthrough of separate chaining using linked list nodes and array buckets.
- 🎥 **[Abdul Bari — Collision Resolution Techniques](https://youtu.be/ZEKy4_3j9X8)** — Comparison between Open Addressing and Chaining.

---

## 🌍 1. Physical Metaphor: The Ring Clips Inside Pigeonholes

Imagine the hotel lobby pigeonholes:
- Two guests, `"Alice"` and `"Bob"`, both produce bucket index **#42** (**Collision**).
- If slot #42 could only hold a single card, Bob would overwrite Alice!
- Instead, slot #42 contains a **Metal Ring Clip (Separate Chain)**.
- Alice's card is clipped to the ring. When Bob arrives, his card is clipped to the same ring.
- When Alice asks for her card: the clerk reaches directly into slot #42 and looks through the 2 cards on that ring, handing her card over in $\mathcal{O}(1)$ time.

---

## ⚡ 2. The Core Algorithmic Invariants

1. **In-Place Value Overwrite:** If a key is already present in the bucket chain, its value MUST be updated in-place. Duplicate keys are strictly prohibited:
   $$\text{for item in bucket: if item.key == key: item.val = val; return}$$
2. **Append on Absence:** Only after a full scan confirms the key is absent do we append a new `[key, val]` pair.
3. **Safe Deletion:** Removing a key requires deleting only that specific pair from the bucket chain without disrupting other colliding items.

---

## 👁️ 3. Visual Model: Separate Chaining Bucket Topology

```text
Title: Separate Chaining Bucket Architecture
========================================================================================
Index Array:
[ 0 ] ──► [ (key=1009, val="A") ] ──► [ (key=2018, val="B") ] ──► None (Collided Chain!)
[ 1 ] ──► None
[ 2 ] ──► [ (key=2, val="C") ] ──► None
[ 3 ] ──► None
...
[ 1008 ] ─► [ (key=1008, val="Z") ] ──► None
========================================================================================
```

---

## ⚠️ 4. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Separate Chaining Practice (LC #706)

1. The "Ghost Append" Past Sentinel Tail:
   - Mistake: Looping `while curr and curr is not self.dumm_tail: curr = curr.next`, then executing
     `curr.next = new_node`.
   - Why it fails: When the while loop finishes, `curr` IS `self.dumm_tail`. Splicing `curr.next = new_node`
     attaches the new node AFTER `dumm_tail`. Because `search_node` terminates at `dumm_tail`, the node is
     permanently stranded outside the searchable boundary and returns -1!
   - Correct: Stop when `curr.next is self.dumm_tail`, then splice `new_node` between `curr` and `self.dumm_tail`.

2. The Overwrite Fallthrough (Duplicate Node Leak):
   - Mistake: In `insert_node`, matching `if curr.key == new_node.key: curr.value = new_node.value; break`.
   - Why it fails: Breaking out of the loop drops execution straight into the tail append block, updating
     the value AND appending an illegal duplicate node at the same time.
   - Correct: Execute an immediate `return` as soon as the in-place overwrite occurs.

3. The "Skipped Firstborn" Sentinel Deletion Offset:
   - Mistake: Starting `curr = self.dummy_head.next` and checking `if curr.next.key == active_node.key:`.
   - Why it fails: Starting at `dummy_head.next` means `curr.next` inspects the SECOND real node. The first
     data node is completely skipped and can never be deleted!
   - Correct: Always anchor predecessor pointer at `curr = self.dummy_head` so `curr.next` checks the first
     real node.

4. In-Place Loop Mutation During Python List Deletion:
   - Mistake: Writing `for item in bucket: if item[0] == key: bucket.remove(item)`.
   - Why it fails: Removing an item while iterating shifts subsequent list indices, corrupting iteration.
   - Correct: Use `for i, item in enumerate(bucket): if item[0] == key: del bucket[i]; return`.
```
