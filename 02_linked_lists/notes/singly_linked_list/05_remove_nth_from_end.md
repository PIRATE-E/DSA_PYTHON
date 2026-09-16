# 📏 Singly Linked List — Remove Nth Node From End (The Fixed-Distance Caliper)

> **Core Identity:** Deleting the $N^{\text{th}}$ node from the rear in a single pass ($O(N)$ time, $O(1)$ space) by maintaining a rigid lead-and-follower distance gap.  
> **Master Anchor Problem:** [`05_lc19_remove_nth_node_from_end.py`](../../code/singly_linked_list/05_lc19_remove_nth_node_from_end.py) (LeetCode #19 — Remove Nth Node From End of List).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — LeetCode 19 Remove Nth Node From End of List](https://youtu.be/XVuQxVej6y8)** — Visual walk-through of the two-pointer gap technique with sentinel dummy head.
- 🎥 **[Striver — Delete Nth Node From End of Linked List](https://youtu.be/3kMKYQ2wNIU)** — Mathematical breakdown comparing the 2-pass approach vs the 1-pass optimal pointer gap.

---

## 🌍 1. Physical Metaphor: The Rigid Steel Caliper

Imagine inspecting a dark tunnel where you don't know the total length:
- You need to mark a pipe located **exactly $n$ meters before the tunnel exit**.
- You hold a pair of steel calipers with its front prong (`fast`) and rear prong (`slow`) locked rigidly at a distance of **$n$ meters**.
- You slide forward through the tunnel. The moment your front prong steps through the exit door (`None`), your rear prong is **physically forced** to be pointing directly at the target location!
- To delete the node, we place our starting point at a **Sentinel Dummy Node** (`dummy = ListNode(0, head)`). This shifts the rear prong to rest on the **predecessor**, letting us bypass the target with `prev.next = target.next`.

---

## ⚡ 2. The 2-Pointer vs 3-Pointer Architectures

### Architecture A: The 3-Pointer Lead & Follower (Learner Implementation)
```python
dummy = ListNode(0, head)
slow = head
bak = dummy
fast = get_upcomming_node(n, slow)  # n steps ahead

while fast:
    bak = slow
    slow = slow.next
    fast = fast.next

bak.next = slow.next  # Bypass slow
return dummy.next
```

### Architecture B: The SDE 2-Pointer Optimization (Start at Dummy)
```python
dummy = ListNode(0, head)
fast = dummy
slow = dummy

# Give fast an (n + 1) step lead from dummy
for _ in range(n + 1):
    fast = fast.next

# Slide both together until fast hits None
while fast:
    slow = slow.next
    fast = fast.next

# slow lands DIRECTLY on the predecessor!
slow.next = slow.next.next
return dummy.next
```

---

## ⚠️ 3. Learner Pitfall Archive & Failure Log

```text
Title: Traps in Remove Nth Node From End of List

1. The Head Deletion Edge Case (n == sz):
   - Trap: When deleting the very first node (head), there is NO predecessor in the input list!
   - Fix: Always anchor a sentinel `dummy = ListNode(0, head)`. The dummy node acts as the guaranteed predecessor for head deletions.

2. The Single-Node List (head = [1], n = 1):
   - Trap: Attempting to dereference `head.next` when head is the only node causes AttributeError if unhandled.
   - Fix: The dummy node absorbs this naturally: `dummy.next = dummy.next.next` results in `dummy.next = None`, returning an empty list `[]`.

3. Target vs Predecessor Landing Confusion:
   - Trap: Landing the rear pointer on the target node itself leaves you with no pointer to the node before it, making deletion impossible in a singly linked list.
   - Fix: Either maintain a `bak` pointer trailing `slow`, OR offset the gap by +1 so `slow` stops on the predecessor.
```
