# 🥞 Decode String (LeetCode #394) — Archetype 2B: Nested State Decoding

> **Problem Focus:** Decode recursively nested multiplier strings encoded as `k[encoded_string]` using a Context Stashing Stack in $O(M)$ time and $O(M)$ space.  
> **Difficulty:** Medium | **Complexity Target:** $O(M)$ Time, $O(M)$ Space (where $M$ is the decoded length)  
> **Official LeetCode Benchmark:** 🟢 Accepted

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Decode String - Leetcode 394 - Python](https://www.youtube.com/watch?v=qB0zZpBJlh8) — Clear visual breakdown of why a single stack storing `(prev_string, k)` snapshots correctly solves arbitrary nesting depths.
- 🎥 **Nick White:** [LeetCode 394. Decode String (Algorithm Explained)](https://www.youtube.com/watch?v=0iQqj5egK9o) — Intuitive step-by-step walkthrough of bracket resolution and multiplier accumulation.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Recursive Serialization & Templating Engines:** Template engines (Jinja2, Handlebars, AST compilers) and compressed data formats (Run-length encoding / RLE, nested chunk payloads) parse nested repeat blocks. When a child scope opens, the parser must suspend (stash) the outer evaluation context on an execution stack, expand the innermost block first, and resume outer compilation upon encountering closing delimiters.
- **Physical Metaphor (The Matryoshka Russian Nesting Dolls):** Imagine opening a large painted wooden doll. Inside is a medium doll, and inside that is a miniature doll. You cannot paint and seal the large outer doll until you paint the miniature inner doll, pack it inside the medium doll, multiply it if needed, and finally seal the large outer doll with the complete sequence.

---

## 🔑 Core Invariant & Mathematical Derivation

### 1. Active State Tracking
Maintain two working accumulators during the single linear pass:
- `current_str`: The active text fragment being assembled at the current nesting level.
- `current_num`: The multiplier count being parsed digit-by-digit.

### 2. Multi-Digit Number Accumulation
Digits arrive char-by-char (e.g. `"100"` as `'1'`, `'0'`, `'0'`). Accumulate via:
$$\text{current\_num} = (\text{current\_num} \times 10) + \text{int}(\text{char})$$

### 3. Context Stashing on `[`
Encountering `[` marks entry into a new child scope. The current world must be frozen:
- Push `(current_num, current_str)` onto `back_str_num_stack`.
- Reset `current_num = 0` and `current_str = ""` for the clean inner scope.

### 4. Context Unfolding & Stitching on `]`
Encountering `]` marks completion of the inner child scope (`inner_str`):
- Pop parent frame `(old_num, old_str)` from the stack.
- The new active string is the parent prefix concatenated with the multiplied inner block:
  $$\text{new\_str} = \text{old\_str} + (\text{old\_num} \times \text{inner\_str})$$

---

## 👁️ Visual Model & ASCII State Trace

### Complete Trace for: `"3[a2[c]]"` ➔ `"accaccacc"`

```text
Char | Action / Rule Applied              | Stack State           | Active State
-----------------------------------------------------------------------------------------------------
'3'  | char.isdigit() ➔ num = 3          | [ ]                   | num = 3, str = ""
'['  | Open bracket ➔ Stash (3, "")      | [ (3, "") ]           | num = 0, str = ""
'a'  | char.isalpha() ➔ Append 'a'       | [ (3, "") ]           | num = 0, str = "a"
'2'  | char.isdigit() ➔ num = 2          | [ (3, "") ]           | num = 2, str = "a"
'['  | Open bracket ➔ Stash (2, "a")     | [ (3, ""), (2, "a") ] | num = 0, str = ""
'c'  | char.isalpha() ➔ Append 'c'       | [ (3, ""), (2, "a") ] | num = 0, str = "c"
-----------------------------------------------------------------------------------------------------
']'  | Pop (2, "a")! Inner is "c"        | [ (3, "") ]           | str = "a" + (2 * "c") = "acc"
-----------------------------------------------------------------------------------------------------
']'  | Pop (3, "")! Inner is "acc"       | [ ]                   | str = "" + (3 * "acc") = "accaccacc"
-----------------------------------------------------------------------------------------------------
End of scan: Return str ➔ "accaccacc"
```

---

## ⚡ Complexity Analysis

- **Time Complexity:** $O(M)$ where $M$ is the total length of the final decoded string. Every character of the output is generated, concatenated, and written to the output buffer in amortized constant time.
- **Space Complexity:** $O(M)$ auxiliary memory for the context stack and string accumulators to store intermediate nested contexts.

---

## ⚠️ The Learner Pitfall Archive

### 1. Multiplying the Wrong String Invariant
- **Mistake:** Writing `collected_string.append(old_num * old_str)`.
- **Trap:** `old_str` is the *parent* text outside the brackets, while `old_num` is the repeat count for the *inside* text. Multiplying `old_str` multiplies the wrong string (often `""` initially), leaving the inner text unmultiplied.
- **Invariant:** Multiply the inner string: `old_num * inner_str`.

### 2. String Inversion / Appending Order Trap
- **Mistake:** Appending the multiplied outside string to the inside list: `['b', 'c'].append(2 * 'a')` $\to$ `'bcaa'`.
- **Trap:** Placing the parent text *after* the inner text reverses the entire string chronology.
- **Invariant:** Parent text precedes child text: `old_str + (old_num * inner_str)`.

### 3. The `*=` Precedence Trap
- **Mistake:** Writing `collected_num *= 10 + int(char)`.
- **Trap:** In Python, `+` binds tighter than `*=`. This evaluates as `collected_num = collected_num * (10 + int(char))`. When `collected_num` starts at 0, $0 \times (10 + d) = 0$, preventing numbers from ever accumulating.
- **Invariant:** Use explicit assignment: `collected_num = collected_num * 10 + int(char)`.

### 4. String Identity (`is`) vs Equality (`==`)
- **Mistake:** `elif char is open_br:`.
- **Trap:** `is` tests memory address identity, not string value equality. While single ASCII chars may be interned in CPython, always use `==` for character comparisons.
