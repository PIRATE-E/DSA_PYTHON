# 🔄 State Space Cycle Detection (Happy Number)

> **Core Identity:** Detecting infinite loops and cycle transitions in numerical transformations by recording visited states in a hash set.  
> **Master Anchor Problem:** LeetCode #202 (Happy Number).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Happy Number (LeetCode 202)](https://youtu.be/ljz85bxOYJ0)** — Hash set cycle detection vs Floyd's Cycle Detection.

---

## 🌍 1. Physical Metaphor: The Roundabout Trap

Imagine driving on a road system where every intersection has a sign: *"Square your digits and sum them to find the next exit."*
- If you reach exit **#1**, you have arrived at your destination (**Happy Number**)!
- What if you keep driving through different exits?
- You carry a notebook (**Hash Set**). Every time you take an exit, you write down its number.
- If you find an exit number that is **already in your notebook**, you have entered an infinite circular roundabout (**Cycle Detected**)! You can never reach #1.

---

## ⚡ 2. The Cycle Invariant

A number transformation sequence either:
1. Converges to $1$ (Happy Number).
2. Traps in an infinite cycle (e.g. the known cycle $4 \to 16 \to 37 \to 58 \to 89 \to 145 \to 42 \to 20 \to 4$).

```python
seen = set()
while n != 1 and n not in seen:
    seen.add(n)
    n = sum(int(digit) ** 2 for digit in str(n))
return n == 1
```

---

## ⚠️ 3. Learner Pitfall Archive & Failure Log

```text
Title: Traps in State Space Cycle Detection

1. Infinite Loop Without Set Termination:
   - Mistake: Running `while n != 1:` without tracking visited states in `seen`.
   - Why it fails: Unhappy numbers loop forever, hanging the program.
   - Correct: Check `if n in seen: return False` on every transition.
```
