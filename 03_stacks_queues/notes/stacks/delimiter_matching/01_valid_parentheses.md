# 🥞 Valid Parentheses (LeetCode #20) — Archetype 1A: Delimiter Matching

> **Problem Focus:** Determine if an input string of bracket delimiters `()[]{}` is syntactically balanced and correctly nested.  
> **Difficulty:** Easy | **Complexity Target:** $O(N)$ Time, $O(N)$ Space  
> **Official LeetCode Benchmark:** 🟢 Accepted (0ms, 19.4 MB)

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Valid Parentheses - Leetcode 20 - Python](https://www.youtube.com/watch?v=WTzjTskDFMg) — Clear visual walk-through of the stack mechanism and hash map lookup.
- 🎥 **Striver (take U forward):** [Check for Balanced Parentheses](https://www.youtube.com/watch?v=wkDfsKijrZ8) — In-depth breakdown of edge cases, empty stack pops, and symmetry conditions.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Compiler & IDE Linters:** Every programming language parser (CPython `ast`, Babel, rustc) maintains a delimiter stack. When you type an opening `{`, the parser pushes the token onto its stack. If a closing `}` is encountered, it must immediately match the topmost open brace, or an `IndentationError` or `SyntaxError: unexpected token` is flagged before code compilation.
- **Physical Metaphor (The Spring-Loaded Plate Dispenser):** Think of a cafeteria plate stacker. You can only place plates on top (push), and the only plate you can inspect or remove is the top one (pop/peek). The most recently added plate must be the first one washed and packed.

---

## 🔑 Core Invariant & Mathematical Derivation

### 1. Parity Invariant
Every valid pair consists of exactly 2 elements (one opener, one closer).
$$\text{If } \text{len}(s) \pmod 2 \ne 0 \implies \text{String can NEVER be balanced} \implies O(1) \text{ early exit}.$$

### 2. LIFO Symmetry Invariant
For any closing bracket $C$ arriving at index $i$, its matching opening bracket $O$ must be the most recently unclosed delimiter in the sequence:
$$\text{Stack Top} == \text{MatchingOpener}(C)$$
If this invariant holds:
1. The pair is resolved: $\text{pop()}$.
2. The sub-expression is eliminated from consideration.
3. If the stack is empty at the end ($\text{len}(\text{stack}) == 0$), the entire string is valid.

---

## 👁️ Visual Model & ASCII State Trace

### Valid Trace: `s = "{[()]}"`

```text
Step | Token | Type  | Action                | Stack State
--------------------------------------------------------------
  0  | START |       | Initialize            | []
  1  |  '{'  | OPEN  | Push '{'              | ['{']
  2  |  '['  | OPEN  | Push '['              | ['{', '[']
  3  |  '('  | OPEN  | Push '('              | ['{', '[', '(']
  4  |  ')'  | CLOSE | Matches top '(' -> Pop| ['{', '[']
  5  |  ']'  | CLOSE | Matches top '[' -> Pop| ['{']
  6  |  '}'  | CLOSE | Matches top '{' -> Pop| []
--------------------------------------------------------------
End of String: len(stack) == 0 -> VALID (True)
```

### Invalid Trace (Interleaved): `s = "([)]"`

```text
Step | Token | Type  | Action                | Stack State
--------------------------------------------------------------
  1  |  '('  | OPEN  | Push '('              | ['(']
  2  |  '['  | OPEN  | Push '['              | ['(', '[']
  3  |  ')'  | CLOSE | Top is '[' != '('     | MISMATCH! -> INVALID (False)
--------------------------------------------------------------
```

---

## ⚡ Complexity Analysis

- **Time Complexity:** $O(N)$ single pass. Each character in $s$ of length $N$ is pushed onto the stack at most once and popped at most once. Hash map lookup is $O(1)$. Total operations $\le 2N \implies O(N)$.
- **Space Complexity:** $O(N)$ auxiliary space. In the worst-case scenario where the string consists entirely of opening brackets (e.g., `"(((((("`), all $N$ characters reside in the stack simultaneously.

---

## ⚠️ The Learner Pitfall Archive

### 1. The Parity Pre-check Advantage
- **Insight:** Checking `if len(s) % 2 != 0: return False` is an effective $O(1)$ fast gate. It eliminates 50% of arbitrary string inputs before touching memory or entering the loop.

### 2. The Empty-Stack Membership Trap
- **Incorrect Code Pattern:**
  ```python
  if len(string_stack) < 1:
      if up_comming_bracket in string_stack:  # ❌ BUG: string_stack is empty []!
          return False
      string_stack.append(up_comming_bracket)
  ```
- **Why It Fails Mathematically:** When `len(string_stack) == 0`, querying `up_comming_bracket in string_stack` searches an empty list, which always returns `False`. A leading closing bracket like `"]"` slips past and gets appended to the stack instead of causing an early exit.
- **Correct Invariant:** Check if the incoming character is a closing bracket via the hash map: `if up_comming_bracket in bracket_mapping: return False`.

### 3. The 3-State vs 2-Branch Pitfall
- **Trap:** Assuming that if an incoming character does not match the stack top, it must be an opening bracket:
  ```python
  if bracket_mapping.get(char) == stack[-1]:
      stack.pop()
  else:
      stack.append(char)  # ❌ Pushes invalid closers onto stack as openers!
  ```
- **Correct FSM:** An incoming character has three distinct identities:
  1. *Valid Closer:* In `bracket_mapping` AND matches top $\implies$ `pop()`.
  2. *Invalid Closer:* In `bracket_mapping` AND fails to match top $\implies$ `return False`.
  3. *Opener:* Not in `bracket_mapping` $\implies$ `push()`.

### 4. stdout / I/O Latency in Tight Loops
- **Trap:** Leaving `print()` statements active inside the character loop.
- **Consequence:** In competitive environments (LeetCode) or production services processing $10^4$ characters, I/O system calls dominate execution time and cause Time Limit Exceeded (TLE). Stripping prints brought runtime to **0ms (100th percentile)**!
