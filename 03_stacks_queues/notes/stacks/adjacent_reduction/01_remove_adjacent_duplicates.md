# 🥞 Remove All Adjacent Duplicates In String (LeetCode #1047) — Archetype 1B

> **Problem Focus:** Repeatedly eliminate adjacent matching character pairs until the string reaches an irreducible unique form.  
> **Difficulty:** Easy | **Complexity Target:** $O(N)$ Linear Time, $O(N)$ Auxiliary Space  
> **Official LeetCode Benchmark:** 🟢 Accepted (First Shot)

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Remove All Adjacent Duplicates In String - Leetcode 1047](https://www.youtube.com/watch?v=EMkTe_tG53g) — Clean explanation of why a stack solves cascading neighbor removals in a single pass.
- 🎥 **Algorithms Made Easy:** [LeetCode 1047 | Remove All Adjacent Duplicates In String](https://www.youtube.com/watch?v=w6mg_KwhiG4) — Visual animations of adjacent character collisions and memory model.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Stream Sanitization & Keystroke Processing:** Text editors and terminal emulators process incoming raw byte streams where backspace characters (`\b`) or erase-word control codes eliminate adjacent tokens. Text compression algorithms and compiler lexers use neighbor reduction to eliminate no-op token sequences (e.g., adjacent empty semicolons or opposite sign inversions).
- **Physical Metaphor (Particle Annihilation / Bubble Shooter):** When two identical matter and antimatter particles collide, both disintegrate into pure energy. The gap between them collapses, bringing previously distant particles into direct contact, which can trigger a chain reaction of cascading secondary annihilations.

---

## 🔑 Core Invariant & Mathematical Derivation

### 1. The Active Left Neighbor Invariant
In a string, removing an adjacent pair causes its left neighbor and right neighbor to become adjacent.
Instead of tracking multi-pointer offsets or re-scanning the string from scratch ($O(N^2)$), the stack's top element is **always the active left neighbor** of the incoming character:
$$\text{Active Left Neighbor} = \text{stack}[-1]$$

### 2. Collision Reduction Rule
For each incoming character $c$:
1. If $\text{len}(\text{stack}) > 0 \text{ and } \text{stack}[-1] == c \implies$ **Collision!** Call $\text{stack.pop()}$ and discard $c$.
2. Else $\implies \text{stack.append}(c)$.

Because every character is pushed at most once and popped at most once:
$$\text{Total Push/Pop Operations} \le 2N \implies O(N) \text{ strict linear time}.$$

---

## 👁️ Visual Model & ASCII State Trace

### Trace for `s = "abbaca"`

```text
Step | Incoming | Stack Top Before | Condition Evaluated | Action           | Stack After
-----------------------------------------------------------------------------------------
  1  |   'a'    | EMPTY            | Empty stack         | Push 'a'         | ['a']
  2  |   'b'    | 'a'              | 'a' != 'b'          | Push 'b'         | ['a', 'b']
  3  |   'b'    | 'b'              | 'b' == 'b' (MATCH!) | Pop 'b'          | ['a']
  4  |   'a'    | 'a'              | 'a' == 'a' (MATCH!) | Pop 'a' (CASCADE)| []
  5  |   'c'    | EMPTY            | Empty stack         | Push 'c'         | ['c']
  6  |   'a'    | 'c'              | 'c' != 'a'          | Push 'a'         | ['c', 'a']
-----------------------------------------------------------------------------------------
Termination: "".join(stack) -> "ca"
```

---

## ⚡ Complexity Analysis

- **Time Complexity:** $O(N)$ single pass. The `for` loop iterates through $N$ characters. Stack `append()` and `pop()` run in $O(1)$ amortized time. Final `"".join(stack)` takes $O(N)$ time. Total runtime is strictly $O(N)$.
- **Space Complexity:** $O(N)$ auxiliary space for the stack storing the surviving characters in the worst-case scenario where all characters are distinct (e.g., `s = "abcdef"`).

---

## ⚠️ The Learner Pitfall Archive

### 1. The Repeated String Replacement Trap ($O(N^2)$ Quadratic Pitfall)
- **Trap:** Using a `while` loop with regex or string replacement:
  ```python
  while any(s[i] == s[i+1] for i in range(len(s)-1)):
      s = s.replace(...)  # ❌ Allocates brand-new string every pass!
  ```
- **Consequence:** For $N = 10^5$, this causes $10^{10}$ operations and triggers severe Time Limit Exceeded (TLE).

### 2. Guarding Stack Access with Short-Circuit Truthiness
- **Learner Invariant:** `if unique_stack and char == unique_stack[-1]:`
- **Why It Matters:** In Python, boolean expressions evaluate left-to-right with short-circuiting. If `unique_stack` is empty (`[]`), the first clause evaluates to `False`, immediately skipping the second clause. This cleanly avoids an `IndexError: list index out of range` without requiring nested `len()` checks.
