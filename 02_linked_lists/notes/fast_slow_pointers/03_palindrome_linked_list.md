# 🐢🐇 Fast & Slow Pointers — Palindrome Linked List

> **Core Identity:** Determining whether a singly linked list is symmetrical in $O(N)$ time and $O(1)$ auxiliary space by orchestrating Floyd's Midpoint Finder and In-Place Arrow Reversal.  
> **Master Anchor Problem:** LeetCode #234 (Palindrome Linked List).  
> **Prerequisites:** LeetCode #876 (Middle of the Linked List), LeetCode #206 (Reverse Linked List).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Palindrome Linked List](https://youtu.be/yOzXms1J6Nk)** — Clean explanation of finding the midpoint, in-place second half reversal, and $O(1)$ space comparison.

---

## 🌍 1. Physical Metaphor: The Foldable Paper Measuring Tape

Imagine a paper measuring tape with numbers printed along it:
1. To check if a long ribbon reads identically forwards and backwards without buying a second ribbon ($O(1)$ extra space), you **fold the ribbon in half**.
2. You align the first half and the flipped second half face-to-face against a mirror.
3. You match the numbers pair by pair from outside in:
   - If every single pair matches until you reach the center crease $\to$ **It is a Palindrome**!
   - If even one number differs $\to$ **Not a Palindrome**!
4. In software engineering, you must **unfold the tape back to its original state** before handing it back to the caller!

---

## 🔑 2. Core Theory & The 3-Step Composite Pipeline

The reason SDE interviewers love LeetCode #234 is that it tests if you can **orchestrate two foundational algorithms together**:

1. **Step 1 — Find Midpoint (Hare & Tortoise / LC #876):**
   - Run `fast` at $2\times$ and `slow` at $1\times$.
   - When `fast` finishes, `slow` lands directly at the start of the second half.
2. **Step 2 — In-Place Reversal of Second Half (LC #206):**
   - Take the sublist starting from `slow` and reverse its arrows in-place using the 3-pointer dance (`prev`, `curr`, `nxt`).
   - The new head of the reversed second half is `prev`.
3. **Step 3 — Two-Pointer Caliper Comparison:**
   - Launch pointer `p1` from `head` and pointer `p2` from `prev`.
   - Walk both forward step-by-step comparing `p1.val == p2.val`.
   - If they match until `p2` reaches `None` $\to$ `True`!
4. **Step 4 — SDE Production Hygiene (List Restoration):**
   - Reverse the second half once again to restore the original list topology before returning.

---

## 👁️ 3. Visual Model: Odd vs Even Midpoint Splitting

### Case A: Even Length List (`1 -> 2 -> 2 -> 1`)
```text
Original:
[ 1 ] ──► [ 2 ] ──► [ 2 ] ──► [ 1 ] ──► None
 ▲                   ▲
head                slow (lands at index 2)

After Reversing Second Half (from slow):
First Half (p1):    [ 1 ] ──► [ 2 ]
                               ▲
                              slow
Second Half (p2):   [ 1 ] ──► [ 2 ] ──► None (reversed!)

Comparison:
p1(1) == p2(1) -> Match!
p1(2) == p2(2) -> Match!
p2 reaches None -> Return True!
```

### Case B: Odd Length List (`1 -> 2 -> 3 -> 2 -> 1`)
```text
Original:
[ 1 ] ──► [ 2 ] ──► [ 3 ] ──► [ 2 ] ──► [ 1 ] ──► None
                     ▲
                    slow (lands at exact center node 3)

After Reversing Second Half (from slow.next):
First Half (p1):    [ 1 ] ──► [ 2 ] ──► [ 3 ]
Second Half (p2):   [ 1 ] ──► [ 2 ] ──► None (reversed!)

Comparison:
p1(1) == p2(1) -> Match!
p1(2) == p2(2) -> Match!
p2 reaches None -> Center node 3 doesn't need a partner. Return True!
```

---

## ⚡ 4. Python Code Blueprint

```python
def isPalindrome(head: ListNode | None) -> bool:
    if not head or not head.next:
        return True

    # 1. Find the end of the first half (slow)
    slow, fast = head, head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    # 2. Reverse the second half in-place
    prev = None
    curr = slow.next
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

    # 3. Check palindrome symmetry
    p1 = head
    p2 = prev
    is_palin = True
    while is_palin and p2:
        if p1.val != p2.val:
            is_palin = False
        p1 = p1.next
        p2 = p2.next

    # 4. SDE Follow-up: Restore list structure
    curr = prev
    prev = None
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    slow.next = prev

    return is_palin
```

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Palindrome List Practice

1. The Array Copy Shortcut (vals == vals[::-1]):
   - Temptation: Extract all values into Python list `vals = []` and check `vals == vals[::-1]`.
   - Why it fails SDE interviews: Consumes O(N) auxiliary heap space, cheating the scavenger-hunt pointer manipulation constraints. Must be solved in O(1) space.

2. Midpoint Condition Trap (while fast and fast.next vs while fast.next and fast.next.next):
   - In LC #876, we used `while fast and fast.next:` to land slow at the second middle of an even list.
   - For Palindromes, stopping slow at the END of the first half (`while fast.next and fast.next.next:`) is far cleaner because `slow.next` cleanly points to the exact start of the second half, leaving `slow` available as the anchor to stitch the restored list back together!

3. List Mutation Side-Effects:
   - Reversing the second half mutates the caller's linked list. In multi-threaded or production systems, mutating data passed by reference without restoring it can corrupt other services reading the list.
   - Always restore the second half before returning!

4. The Step-Counter Caliper Invariant (Learner Innovation):
   - Innovation: Instead of relying on pointer `None` terminations, tracking `start_inx += 1` during the Hare & Tortoise traversal yields the exact half-length of the list.
   - Using `while start_inx:` to compare nodes bounds the comparison to exactly the mirrored pairs and naturally skips the unpartnered middle node on odd-length lists!
```
