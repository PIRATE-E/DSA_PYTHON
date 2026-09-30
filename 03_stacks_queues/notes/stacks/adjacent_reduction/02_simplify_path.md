# 🥞 Simplify Path (LeetCode #71) — Archetype 1B: Path Normalization

> **Problem Focus:** Transform a raw Unix-style absolute file path into its simplified canonical path.  
> **Difficulty:** Medium | **Complexity Target:** $O(N)$ Linear Time, $O(N)$ Auxiliary Space  
> **Official LeetCode Benchmark:** 🟢 Accepted

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Simplify Path - Leetcode 71 - Python](https://www.youtube.com/watch?v=qYlHrAKJfyA) — Superb walk-through of string tokenization on `/`, handling `..`, and avoiding regex pitfalls.
- 🎥 **Kevin Naughton Jr.:** [LeetCode Simplify Path Solution Explained - Java](https://www.youtube.com/watch?v=hZ7pODoU_bI) — Clear visual breakdown of the directory stack transitions and boundary conditions.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **OS Virtual File Systems & Web Security:** Operating system kernels (Linux VFS) resolve relative and absolute path references to locate inodes on disk. Web servers (Nginx, Apache, Express) must canonicalize every requested URL to prevent **Path Traversal / Directory Traversal Vulnerabilities** (e.g., an attacker requesting `/images/../../../../etc/passwd` to escape the web root).
- **Physical Metaphor (The Hiking Breadcrumb Trail):** Walking deeper into forest valleys leaves breadcrumbs (directory names) behind you. Seeing a `.` sign means you are already standing at your current spot (stay put). Seeing a `..` sign means take a step backward and pick up the last breadcrumb (pop the directory stack). If you are already at the park gate (root `/`), taking a step back does nothing—you cannot leave the park!

---

## 🔑 Core Invariant & Mathematical Derivation

### 1. Token Partitioning via `str.split('/')`
Splitting on `/` automatically collapses multiple consecutive slashes `///` into empty strings `""`.
Every token strictly falls into one of three behavioral categories:
1. **No-op Tokens (`""` or `"."`):** Ignore completely.
2. **Parent Directory (`".."`):** If stack is non-empty, `stack.pop()`. If stack is empty, do nothing (root boundary invariant).
3. **Valid Directory Names (e.g. `"home"`, `"foo"`, `"..."`):** Append token to stack: `stack.append(token)`.

### 2. The Canonical Path Invariant
A canonical Unix path must:
- Start with a single leading slash `/`.
- Separate directory segments with a single `/`.
- Have no trailing slash (unless the path is just root `/`).
Assembly rule:
$$\text{Canonical Path} = \text{"/"} + \text{"/".join}(\text{stack})$$
If the stack is empty, this naturally evaluates to `"/"`.

---

## 👁️ Visual Model & ASCII State Trace

### Trace for `path = "/a/./b/../../c/"`

```text
Token   | Meaning            | Action                          | Stack Content
-------------------------------------------------------------------------------
  ''    | Leading slash      | No-op (empty run)               | []
 'a'    | Directory name     | Descend into 'a' -> Push 'a'    | ['a']
 '.'    | Current directory  | No-op (stay in 'a')             | ['a']
 'b'    | Directory name     | Descend into 'b' -> Push 'b'    | ['a', 'b']
 '..'   | Parent directory   | Ascend out of 'b' -> Pop 'b'    | ['a']
 '..'   | Parent directory   | Ascend out of 'a' -> Pop 'a'    | []
 'c'    | Directory name     | Descend into 'c' -> Push 'c'    | ['c']
  ''    | Trailing slash     | No-op (empty run)               | ['c']
-------------------------------------------------------------------------------
Final Canonical Assembly: "/" + "/".join(['c']) -> "/c"
```

---

## ⚡ Complexity Analysis

- **Time Complexity:** $O(N)$ linear time. Splitting the string takes $O(N)$. Iterating through tokens performs $O(1)$ push/pop operations. The final join takes $O(N)$. Total time is strictly $O(N)$.
- **Space Complexity:** $O(N)$ auxiliary space for the directory stack and token list.

---

## ⚠️ The Learner Pitfall Archive

### 1. The Valid Multi-Period Directory Trap
- **Trap:** Assuming any token containing periods should be treated as `.` or `..`.
- **Unix Specification:** In Unix, filenames with three or more periods (like `"..."` or `"...."`) or periods with letters (like `".profile"`) are completely valid folder or file names! Only exact matches for `"."` and `".."` represent traversal directives.

### 2. The Root Underflow Trap
- **Trap:** Calling `stack.pop()` when `token == ".."` without checking if the stack is empty.
- **Consequence:** Triggers `IndexError: pop from empty list` on inputs like `"/../"`. Root boundary protection requires guarding: `if stack: stack.pop()`.

### 3. Leading Slash Sentinel Invariant
- **Learner Technique:** Inserting `""` into `valid_path_stack` so that `"/".join(stack)` automatically prepends `/`.
- **Takeaway:** While functional, standard Python convention cleanly joins without dummy sentinels using `'/' + '/'.join(stack)`. Both produce identical $O(N)$ canonical outputs.
