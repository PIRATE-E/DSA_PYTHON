# 🔗 Singly Linked List — Merge Two Sorted Lists (The Zipper Merge)

> **Core Identity:** Merging two sorted linked lists into a single sorted list in $O(M + N)$ time and $O(1)$ auxiliary space by splicing existing nodes without creating new data nodes.  
> **Master Anchor Problem:** [`04_lc21_merge_two_sorted_lists.py`](../../code/singly_linked_list/04_lc21_merge_two_sorted_lists.py) (LeetCode #21 — Merge Two Sorted Lists).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode LeetCode 21 — Merge Two Sorted Lists](https://youtu.be/XIdigk956u0)** — Visual step-by-step trace of Sentinel Dummy Node and Tail pointer movement.
- 🎥 **[Ned Batchelder — Facts and Myths About Python Names and Values (PyCon)](https://youtu.be/_AEJHKGk9ns)** — Essential reference for understanding Python pointer mutation (`tail.next = x`) vs variable rebinding (`tail = x`).

---

## 🌍 1. Physical Metaphor: The Zipper & The Two Train Lines

Imagine two sorted lines of train cars arriving at a central junction:
- Track 1: `[1] -> [2] -> [4]`
- Track 2: `[1] -> [3] -> [4]`
- You place one temporary locomotive on the main track: **The Sentinel Dummy Node** (`dummy = ListNode(0)`).
- You stand at the rear of this main track as the yardmaster: **The Tail Pointer** (`tail = dummy`).
- You look at the front car of Track 1 vs Track 2. Whichever is smaller, you uncouple and latch its coupler to your active rear hook (`tail.next = smaller_car`).
- You step backward onto that newly attached car (`tail = tail.next`).
- When one track is empty, you don't uncouple cars one by one: you simply latch your rear hook to the front of the remaining train, and the **entire train pulls in at once**!

---

## ⚡ 2. The Python Code Blueprint

```python
def mergeTwoLists(list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
    # 1. Create a stationary sentinel anchor
    dummy = ListNode(0)
    # 2. Create an active building cursor
    tail = dummy
    
    # 3. Zipper comparison loop while both lists have cars
    while list1 and list2:
        if list1.val <= list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next
        
    # 4. Whole-Train Hitch: attach remaining cars in O(1) in a single line!
    tail.next = list1 if list1 else list2
    
    # 5. Return head of the real merged chain (skipping dummy)
    return dummy.next
```

---

## ⚠️ 3. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Merge Two Sorted Lists Practice

1. The Variable Rebinding Blunder (start = list1 vs tail.next = list1):
   - Mistake: Writing `start = list1` at lines 111/113 instead of `tail.next = list1`.
   - Why it fails: `start = list1` only changes which object the variable 'start' labels. It never updates the physical `.next` pointer of the merged chain! The rest of list1 is completely lost.
   - Rule: To grow a chain, ALWAYS mutate the hook: `tail.next = ...`.

2. The Anchor vs Cursor Identity Confusion:
   - Mistake: Naming the moving cursor `dummy` and the stationary anchor `start`.
   - Why it causes confusion: You advance `dummy = dummy.next` while `start` stays at the root. It creates severe mental friction because "dummy" is universally taught as the stationary anchor!
   - Canonical Convention: `dummy` = stationary anchor (returns `dummy.next`). `tail` (or `curr`) = moving cursor.

3. The Redundant Remainder While-Loop Myth:
   - Confusion: Wondering why we don't need a loop like `while list2: tail.next = list2.next`.
   - Invariant: Nodes in list2 are ALREADY connected to each other! Writing `tail.next = list2` attaches the head of list2 AND every car behind it in O(1) time.

4. The Intrusive Splicing Trap (Weaving list2 into list1 in-place):
   - Mistake: Trying to insert list2 nodes between list1 nodes without an external tail pointer.
   - Why it fails: Splicing node 11 into list1 overwrites 11's `.next` pointer to point to list1. When list2 tries to advance from 11, it gets hijacked into list1 and severs the rest of list2!
```
