# 🥞 Evaluate Reverse Polish Notation (LeetCode #150) — Archetype 2A: Expression Evaluation

> **Problem Focus:** Evaluate an arithmetic expression in Reverse Polish Notation (Postfix) using a stack machine with $O(N)$ linear time and zero-truncation integer division.  
> **Difficulty:** Medium | **Complexity Target:** $O(N)$ Time, $O(N)$ Space  
> **Official LeetCode Benchmark:** 🟢 Accepted

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Evaluate Reverse Polish Notation - Leetcode 150 - Python](https://www.youtube.com/watch?v=iu1kO1l65pc) — Concise walk-through of the operand stack machine, operator popping order, and handling negative numbers.
- 🎥 **Striver (take U forward):** [Infix, Postfix, and Prefix Expressions Evaluation](https://takeuforward.org/data-structure/infix-to-postfix/) — Theoretical foundation of compiler expression evaluation and why postfix notation eliminates operator precedence tables.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Compiler Bytecode Interpreters & Virtual Machines:** The Java Virtual Machine (JVM bytecode), Python bytecode (`eval` / `dis` module), and Adobe PostScript all execute expressions using an operand stack machine. Infix expressions (`3 + 4 * 2`) are inherently ambiguous without parenthesis parsing and precedence lookups. Compilers convert infix source code into postfix (RPN) bytecodes (`3 4 2 * +`), which hardware and interpreters execute in a single linear pass with zero backtracking.
- **Physical Metaphor (The Assembly Workbench):** Imagine a factory conveyor belt delivering parts (numbers) and tool stamps (operators). As parts arrive, you stack them vertically on your workbench. When a tool stamp arrives (e.g., "multiply"), you pick up the top two parts, combine them with the tool, and place the resulting composite part back on the stack.

---

## 🔑 Core Invariant & Mathematical Derivation

### 1. The Postfix Evaluation Invariant
- **Operands (Numbers):** Pushed directly onto the operand stack waiting to be consumed.
- **Operators (`+`, `-`, `*`, `/`):** Every binary operator consumes exactly two values and pushes one value:
  $$\text{Stack: } [\dots, a, b] \xrightarrow{\text{operator } \odot} \text{Stack: } [\dots, (a \odot b)]$$

### 2. Operand Popping Order
- The stack top is the **right operand** ($b$):
  $$b = \text{stack.pop}()$$
- The element beneath it is the **left operand** ($a$):
  $$a = \text{stack.pop}()$$
- For non-commutative operations:
  - Subtraction: $a - b$ (left minus right).
  - Division: $a / b$ (left divided by right).

### 3. Truncation Toward Zero ($\text{trunc}$)
- In Python, the `//` operator performs floor division, rounding down toward $-\infty$:
  $$-3 // 2 = -2 \quad (\text{INCORRECT for LeetCode})$$
- Truncation toward zero discards the fractional part:
  $$\text{int}(-3 / 2) = \text{int}(-1.5) = -1 \quad (\text{CORRECT})$$

---

## 👁️ Visual Model & ASCII State Trace

### Evaluation Trace for: `["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]`

```text
Token | Action / Operation                   | Stack (Bottom ➔ Top)
-----------------------------------------------------------------------------
"10"  | Push 10                              | [10]
"6"   | Push 6                               | [10, 6]
"9"   | Push 9                               | [10, 6, 9]
"3"   | Push 3                               | [10, 6, 9, 3]
"+"   | Pop 3, 9 ➔ 9 + 3 = 12 ➔ Push 12      | [10, 6, 12]
"-11" | Push -11                             | [10, 6, 12, -11]
"*"   | Pop -11, 12 ➔ 12 * -11 = -132 ➔ Push | [10, 6, -132]
"/"   | Pop -132, 6 ➔ int(6 / -132) = 0 ➔ Push| [10, 0]
"*"   | Pop 0, 10 ➔ 10 * 0 = 0 ➔ Push 0      | [0]
"17"  | Push 17                              | [0, 17]
"+"   | Pop 17, 0 ➔ 0 + 17 = 17 ➔ Push 17    | [17]
"5"   | Push 5                               | [17, 5]
"+"   | Pop 5, 17 ➔ 17 + 5 = 22 ➔ Push 22    | [22]
-----------------------------------------------------------------------------
Final Result: stack[0] = 22
```

---

## ⚡ Complexity Analysis

- **Time Complexity:** $O(N)$ single linear pass. Each token is scanned once, pushed at most once, and popped at most once.
- **Space Complexity:** $O(N)$ auxiliary space for the operand stack (stores at most $(N + 1) / 2$ numbers simultaneously).

---

## ⚠️ The Learner Pitfall Archive

### 1. Operand Popping Order Inversion Trap
- **Trap:** Popping the top element into a variable called `left` and the next into `right`, and computing `left - right`.
- **Reality:** Because LIFO inverts insertion order, the first element popped is the **second (right)** operand, and the second element popped is the **first (left)** operand.
- **Rule:** Always assign `right = stack.pop()`, `left = stack.pop()`, then compute `left - right` and `int(left / right)`.

### 2. Python Floor Division (`//`) vs Zero-Truncation (`int(/)`)
- **Trap:** Using `a // b`.
- **Counter-example:** `10 / -3`. In standard mathematics truncated toward zero, the result is `-3`. However, Python floor division `-3.33 // 1` yields `-4`, causing subtle test case failures on negative numbers.
- **Rule:** Use `int(a / b)` or `int(float(a) / b)`.

### 3. Function Call Overhead & Built-in Dispatch
- **Custom Methods on `self`:** Defining `self._plus`, `self._minus` introduces attribute resolution and Python frame allocation overhead.
- **`operator` Module:** Using `import operator` (`operator.add`, `operator.sub`) executes in compiled C without judge import penalty.
- **Direct Inline `if/elif`:** The absolute fastest in LeetCode benchmarks because it avoids dictionary lookups and function call frames entirely.
