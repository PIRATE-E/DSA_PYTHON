# 🐢🐇 Fast & Slow Pointers — Floyd's Cycle Detection & Cycle Start Math

> **Core Identity:** Detecting whether a linked list contains an infinite cycle in $O(N)$ time and $O(1)$ space, and locating the exact node where the cycle begins.  
> **Master Anchor Problems:** LeetCode #141 (Linked List Cycle), LeetCode #142 (Linked List Cycle II — Find Cycle Start), LeetCode #287 (Find the Duplicate Number).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[Techdose — Find Starting Point of Cycle in Linked List](https://youtu.be/jDP1NkjVjWQ)** — The crystal-clear $L_1 = C - L_2$ intuitive runway derivation.
- 🎥 **[NeetCode LeetCode 141 — Linked List Cycle](https://youtu.be/gBTe7lFR3vc)** — Fast and slow pointer loop meeting proof.
- 🎥 **[NeetCode LeetCode 142 — Linked List Cycle II](https://youtu.be/k2q247k2BvE)** — Floyd's algorithm walk-through and cycle entrance mechanics.

---

## 🌍 1. Physical Metaphor: The Airport Runway & Circular Baggage Carousel

Imagine an airport terminal layout:
1. **The Runway / Approach Road ($L_1$):** A straight, one-way hallway from the entrance (**`head`**) to the baggage claim gate (**Cycle Entrance**).
2. **The Circular Carousel ($C$):** A continuous circular belt with $C$ total positions/nodes looping back to the baggage claim gate.
3. Two inspectors (**`fast`** moving at $2\text{ steps/tick}$ and **`slow`** walking at $1\text{ step/tick}$) enter from `head`:
   - While on the runway ($L_1$), `fast` stays ahead.
   - Once inside the loop ($C$), their relative closing speed is $2 - 1 = 1\text{ step/tick}$.
   - Every tick, `fast` gains exactly 1 step on `slow`. Therefore, `fast` **MUST lap and collide with `slow`** inside the loop!

```text
Title: Intuitive Runway & Circular Carousel Geometry

Straight Runway (Length = L1)           Circular Loop (Total Circumference = C)
Head ════════════════════════► [ Cycle Entrance ] ──────────────┐
◄─────────── L1 ─────────────►        ▲                         │
                                      │                      L2 │
                              (C - L2)│                         ▼
                                      └──────────────── [ Meeting Point ]
                                      ◄─────────── Total Loop: C ──────────►
```

---

## 🎯 2. Intuitive Derivation of the Cycle Entrance ($L_1 = C - L_2$)

Forget memorizing abstract algebraic formulas. Look at the physical distances:

### Step 1: Define the Physical Segments
- **$L_1$**: Distance from `head` to the **Cycle Entrance Node** (the straight runway).
- **$C$**: Total number of nodes in the circular loop (the perimeter).
- **$L_2$**: Distance traveled inside the loop from the entrance to the first **Meeting Point**.
- **$C - L_2$**: The remaining distance inside the loop to complete the circle and return to the entrance!

---

### Step 2: Distance Traveled Upon First Collision
When `slow` and `fast` collide at `[ Meeting Point ]`:
1. **`slow`** walked the runway once ($L_1$) and entered the loop by $L_2$:
   $$\text{Distance}(\text{slow}) = L_1 + L_2$$
2. **`fast`** ran twice as fast. It covered the runway ($L_1$), circled the loop $n$ times ($n \cdot C$), and reached the meeting point ($L_2$):
   $$\text{Distance}(\text{fast}) = L_1 + L_2 + n \cdot C$$

---

### Step 3: Solve the Speed Relation ($2 \times \text{slow} = \text{fast}$)
Because `fast` covers exactly twice the distance of `slow`:
$$2 \cdot \text{Distance}(\text{slow}) = \text{Distance}(\text{fast})$$
$$2(L_1 + L_2) = L_1 + L_2 + n \cdot C$$
$$2L_1 + 2L_2 = L_1 + L_2 + n \cdot C$$

Subtract $(L_1 + L_2)$ from both sides:
$$L_1 + L_2 = n \cdot C$$

Now subtract $L_2$ to isolate the runway distance $L_1$:
$$L_1 = n \cdot C - L_2$$

Rewriting $n \cdot C - L_2$ as $(n - 1)C + (C - L_2)$:
For the fundamental case where $n = 1$ (fast completes 1 lap before meeting):
$$\mathbf{L_1 = C - L_2}$$

*(If $n > 1$, pointer 2 simply spins $(n - 1)$ extra full laps before meeting, landing on the exact same node).*

---

### 💡 The Physical Meaning of $\mathbf{L_1 = C - L_2}$
Look at what the two sides of the equation represent:
- **Left Side ($L_1$):** Distance from `head` to the Cycle Entrance.
- **Right Side ($C - L_2$):** Remaining distance from the Meeting Point to the Cycle Entrance.

> **💡 The Universal Takeaway:**  
> The distance from the start of the list to the cycle entrance **is identical** to the remaining distance from the meeting point back to the cycle entrance!

---

## 🚀 3. The 2-Phase Algorithm Walkthrough

```text
Title: 2-Phase Execution Protocol (LeetCode #142)

Phase 1: Collision Detection
• Start both slow and fast at head.
• Advance slow by 1, fast by 2.
• If fast or fast.next hits None -> No cycle! Return None.
• If slow == fast -> Collision confirmed! Proceed to Phase 2.

Phase 2: Cycle Entrance Discovery
• Reset slow = head. Keep fast at [ Meeting Point ].
• Advance BOTH pointers at single speed (1x):
  slow = slow.next
  fast = fast.next
• slow travels L1 steps.
• fast travels (C - L2) steps.
• Because L1 == C - L2, their collision point IS the Cycle Entrance!
```

---

## ⚡ 4. Python Code Blueprints

### Part A: Cycle Detection (LeetCode #141)
```python
def hasCycle(head: ListNode | None) -> bool:
    slow = head
    fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
            
    return False
```

### Part B: Find Cycle Entrance (LeetCode #142)
```python
def detectCycle(head: ListNode | None) -> ListNode | None:
    slow = head
    fast = head
    
    # Phase 1: Detect Collision at Meeting Point
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return None  # Linear list (no cycle)
        
    # Phase 2: Find Cycle Entrance (Both march at 1x speed)
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next
        
    return slow  # Both collide at Cycle Entrance!
```

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Floyd's Cycle Practice

1. Moving fast at 2x during Phase 2 (Finding Entrance):
   - Mistake: Keeping `fast = fast.next.next` during the second phase.
   - Why it fails: Phase 2 relies on L1 == C - L2 (equal distance). BOTH pointers must move at exactly 1x speed (`slow = slow.next`, `fast = fast.next`) to traverse their respective segments in the same number of steps!

2. Starting slow at Dummy (`slow = dummy, fast = head`):
   - Learner Innovation: Starting `slow = dummy` worked nicely in LC #141 to avoid the initial step-0 collision check.
   - Caution for Phase 2 (LC #142): In LC #142, the proof L1 = C - L2 requires slow to start at `head`! If slow starts at `dummy`, runway distance becomes (L1 + 1), which shifts the Phase 2 meeting point by +1 node and misses the cycle entrance. Both slow and fast MUST start at head.

3. The `while slow != fast:` Termination Invariant:
   - Notice that if the cycle begins at `head` (pos = 0, so L1 = 0), the meeting point will be `head` as well!
   - Resetting `slow = head` immediately satisfies `slow == fast` before the Phase 2 loop even runs.
   - A `while slow != fast:` loop elegantly handles this: if already equal, it does 0 iterations and immediately returns `head`!

4. The Step-0 Pre-Condition Suffocation (`while fast and fast.next and fast != slow:`):
   - Trap: Attempting to put the collision condition directly in the `while` header. Because both `slow` and `fast` start at `head`, `fast != slow` evaluates to `False` at tick 0 before the loop runs even once! Both pointers stay frozen at `head`.
   - Resolution: Advance pointers FIRST (`slow = slow.next`, `fast = fast.next.next`) and evaluate collision post-step. Either use a walrus assignment (`if has_cycle := (fast == slow): break`) with an `if not has_cycle: return None` guard, or Python's `while ... else:` construct.
```
