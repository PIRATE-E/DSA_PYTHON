# 🥞 Minimum Remove to Make Valid Parentheses (LeetCode #1249) — Archetype 1A

> **Problem Focus:** Remove the minimum number of invalid parentheses from a string containing letters, `(`, and `)` to produce a valid parentheses string.  
> **Difficulty:** Medium | **Complexity Target:** $O(N)$ Linear Time, $O(N)$ Auxiliary Space  
> **Official LeetCode Benchmark:** 🟢 Accepted

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Minimum Remove to Make Valid Parentheses - Leetcode 1249](https://www.youtube.com/watch?v=nnHX2OX84Z8) — In-depth breakdown of the index-stack approach and building the output string in $O(N)$ time.
- 🎥 **Techdose:** [Minimum Remove to Make Valid Parentheses | Leetcode #1249](https://www.youtube.com/watch?v=thLgkQloQKo) — Clear visual diagrams illustrating why indices must be tracked to delete unclosed opening brackets.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Compiler AST Error Recovery:** When parsing code with missing or extra braces, production compilers (`rustc`, `clang`, TypeScript) do not simply crash with a fatal error on the first syntax discrepancy. They invoke error-recovery routines that discard invalid delimiter tokens so the parser can construct a valid AST for the rest of the source file.
- **Physical Metaphor (The Defect Tagging Conveyor Belt):** Imagine parts moving along a factory conveyor belt. You cannot stop the belt to yank parts out mid-stream (which would shift positions and cause bottlenecks). Instead, an inspector slaps red stickers (indices) on defective parts. At the end of the line, only parts without red stickers are packed into boxes.

---

## 🔑 Core Invariant & Mathematical Derivation

### 1. The Index-Stack Paradigm
In boolean validation (LC #20) or counting (LC #921), we only needed to know *if* brackets matched or *how many* were missing. In string reconstruction, when an opening bracket is never closed, we must know **its exact position** in the string to delete it:
$$\text{Stack Stores: } [\text{index}_0, \text{index}_1, \dots, \text{index}_k] \quad \text{where } s[\text{index}_k] == \text{'('}$$

### 2. The 3 Token Rules
1. **Letters (`a`–`z`):** Completely inert; pass through without touching the stack.
2. **Closing `)`:**
   - If `len(stack) > 0`: pop the matching `(` index (valid pair resolved).
   - If `len(stack) == 0`: orphan closer! Mark this current index as invalid immediately.
3. **Opening `(`:** Push its index onto the stack. At string termination, every index remaining on the stack represents an unclosed opening bracket and must be marked as invalid.

### 3. Python String Immutability Invariant
Python strings cannot be modified in place. Performing string slicing `s = s[:i] + s[i+1:]` inside a loop copies the entire string each time, yielding unacceptable $O(N^2)$ quadratic time.
Converting to a list `chars_list = list(s)`, setting invalid indices to `""`, and calling `"".join(chars_list)` maintains strict $O(N)$ linear time.

---

## 👁️ Visual Model & ASCII State Trace

### Trace for `s = "a)b(c)d"`

```text
Index | Char | Token Category  | Stack Action         | Invalid Set
-------------------------------------------------------------------
  0   | 'a'  | Letter          | Pass through         | {}
  1   | ')'  | Orphan Closer   | Stack is empty! Mark | {1}
  2   | 'b'  | Letter          | Pass through         | {1}
  3   | '('  | Open Bracket    | Push index 3         | {1}
  4   | 'c'  | Letter          | Pass through         | {1}
  5   | ')'  | Matching Closer | Matches top (3)! Pop | {1}
  6   | 'd'  | Letter          | Pass through         | {1}
-------------------------------------------------------------------
Post-Loop Stack Check: Stack is empty [] -> No unclosed openers.
Final Filter: chars_list[1] = "" -> "".join(chars_list) -> "ab(c)d"
```

---

## ⚡ Complexity Analysis

- **Time Complexity:** $O(N)$ single pass to parse + $O(N)$ list mutation and string join $\implies O(N)$ linear time.
- **Space Complexity:** $O(N)$ auxiliary space for `chars_list`, `opening_bracket_stack`, and `invalid_inx_set`.

---

## ⚠️ The Learner Pitfall Archive

### 1. The Mutating For-Loop Trap
- **The Bug:**
  ```python
  if len(opening_bracket_stack):
      for _, _ in enumerate(opening_bracket_stack):
          invalid_inx_set.add(opening_bracket_stack.pop())  # ❌ Truncates loop early!
  ```
- **Why It Fails Mathematically:** Python's `for` loop maintains an internal counter index ($0, 1, 2, \dots$). Calling `.pop()` shrinks the list from the right. On index 1, if the remaining list length is 1, the loop terminates immediately! Index `0` is never visited and remains stranded on the stack, causing phantom unclosed `'('` brackets in tests like `"))(("` and `"((("`.
- **The Fix:** Use a `while opening_bracket_stack:` loop or direct set update:
  ```python
  while opening_bracket_stack:
      invalid_inx_set.add(opening_bracket_stack.pop())
  # OR: invalid_inx_set.update(opening_bracket_stack)
  ```

### 2. Slicing Strings Inside Loops ($O(N^2)$ Trap)
- **Trap:** Writing `s = s[:i] + s[i+1:]` for each invalid index.
- **Consequence:** Copying a $10^5$-character string repeatedly causes Time Limit Exceeded (TLE) on LeetCode. Always use list substitution and `"".join()`.
