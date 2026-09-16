# 🌐 Doubly Linked List — Design Browser History (LeetCode #1472)

> **Core Identity:** Real-world browser navigation state machine using a Doubly Linked List to support $O(\text{steps})$ back/forward jumps and $O(1)$ forward-history truncation upon visiting a new URL.  
> **Master Anchor Problem:** LeetCode #1472 (Design Browser History).  
> **Prerequisites:** Doubly Linked List Node Anatomy (`val`, `prev`, `next`).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Design Browser History](https://youtu.be/mG3cU4l5Qk4)** — Complete breakdown of Doubly Linked List vs Dynamic Array for browser navigation.

---

## 🌍 1. Physical Metaphor: The Web Browser Tab & Cassette Tape

Imagine the **Back** and **Forward** buttons in Chrome or Firefox:
1. **The Navigation Tape:**
   - Every website you visit is recorded as a frame on a magnetic tape.
   - You have a **`curr` read-head** pointing to the active web page.
2. **Clicking the Back Button (`back(steps)`):**
   - The tape rewinds to the left: `curr = curr.prev`.
   - If you try to rewind 100 steps but only visited 2 pages, the tape stops at the very beginning (the homepage). It **never runs off the edge into `None`**!
3. **Clicking the Forward Button (`forward(steps)`):**
   - The tape fast-forwards to the right: `curr = curr.next`.
   - It stops at the latest page visited.
4. **Visiting a Brand New Page (`visit(url)`):**
   - If you are in the middle of your history (e.g. you clicked Back twice) and you type a new URL into the address bar, **everything in front of you is cut off and thrown into the garbage**!
   - A new node is attached immediately after `curr`, and `curr` moves to it.

```text
Title: Browser History Doubly Linked List State Transitions

State 1: Visit "google.com" -> "facebook.com" -> "youtube.com"
[ google.com ] <═════> [ facebook.com ] <═════> [ youtube.com ]
                                                       ▲
                                                      curr

State 2: back(1) moves curr left:
[ google.com ] <═════> [ facebook.com ] <═════> [ youtube.com ]
                              ▲
                             curr

State 3: visit("linkedin.com") cuts off "youtube.com" and attaches new node:
[ google.com ] <═════> [ facebook.com ] <═════> [ linkedin.com ] ──► None
                                                       ▲
                                                      curr
("youtube.com" is severed and garbage collected!)
```

---

## 🔑 2. Core Operations & The 2-Way Contract

### 1. `__init__(homepage: str)`
- Allocate a new `Node(homepage)`.
- Point `self.curr` to this node.

### 2. `visit(url: str) -> None`
- Allocate `new_node = Node(url)`.
- Connect forward link: `self.curr.next = new_node`.
- Connect backward link: `new_node.prev = self.curr`.
- Advance cursor: `self.curr = new_node`.
- **Note:** By setting `self.curr.next = new_node`, any previous nodes that followed `self.curr` are automatically severed from `self.curr` and deallocated!

### 3. `back(steps: int) -> str`
- While `steps > 0` and `self.curr.prev is not None`:
  - `self.curr = self.curr.prev`
  - `steps -= 1`
- Return `self.curr.url`.

### 4. `forward(steps: int) -> str`
- While `steps > 0` and `self.curr.next is not None`:
  - `self.curr = self.curr.next`
  - `steps -= 1`
- Return `self.curr.url`.

---

## ⚡ 3. Python Code Blueprint

```python
class Node:
    def __init__(self, url: str):
        self.url = url
        self.prev: Node | None = None
        self.next: Node | None = None

class BrowserHistory:
    def __init__(self, homepage: str):
        self.curr = Node(homepage)

    def visit(self, url: str) -> None:
        new_node = Node(url)
        self.curr.next = new_node
        new_node.prev = self.curr
        self.curr = new_node

    def back(self, steps: int) -> str:
        while steps > 0 and self.curr.prev:
            self.curr = self.curr.prev
            steps -= 1
        return self.curr.url

    def forward(self, steps: int) -> str:
        while steps > 0 and self.curr.next:
            self.curr = self.curr.next
            steps -= 1
        return self.curr.url
```

---

## ⚠️ 4. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Browser History Practice

1. The Dangling Forward Pointer Trap:
   - Mistake: Doing `new_node.prev = self.curr; self.curr = new_node` without setting `self.curr.next = new_node`.
   - Why it fails: The forward link from the old current node is broken, leaving the list disconnected.

2. Stepping Past the Boundary into None:
   - Mistake: Writing `while steps > 0: self.curr = self.curr.prev; steps -= 1`.
   - Why it fails: If steps exceeds the distance to the homepage, `self.curr` becomes `None`, throwing AttributeError on `self.curr.url`.
   - Rule: Always guard the step with `while steps > 0 and self.curr.prev:`.

3. Complexity Comparison (DLL vs Dynamic Array):
   - Doubly Linked List: visit is strictly O(1) pointer hitching; back/forward is O(steps).
   - Array / List: back/forward is O(1) index arithmetic; visit requires truncating the list in O(K) where K is number of forward elements.

4. The Sentinel String Check & Dormant Tail Trap (Learner Architecture):
   - Trap: Checking `.url != 'sentinal_head'` to stop back navigation. When `visit()` assigns `self.curr.next = new_page_node`, `new_page_node.next` remains `None`, leaving `sentinal_tail` detached. Furthermore, string comparisons add per-step overhead and create collision risks if a domain matches the sentinel string.
   - SDE Insight: In linear history navigation, `homepage.prev = None` and `latest.next = None` serve as natural terminal boundaries. Sentinels shine brightest in collections requiring arbitrary middle deletions (like LRU Cache), whereas linear history is simplest with natural `None` terminals.
```
