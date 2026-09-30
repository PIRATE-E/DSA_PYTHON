# ⛓️ Longest Consecutive Sequence & Streak Boundaries

> **Core Identity:** Extracting the maximum consecutive range of integers from an unsorted array in strict $\mathcal{O}(N)$ time by identifying true sequence heads (`x - 1 not in set`) and walking streaks forward.  
> **Master Anchor Problem:** LeetCode #128 (Longest Consecutive Sequence).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Longest Consecutive Sequence (LeetCode 128)](https://youtu.be/P6RZZMu_maU)** — Visual explanation of left-boundary filtering and why it guarantees linear time.

---

## 🌍 1. Physical Metaphor: The Chain Link Isolator

Imagine a box of scattered chain links with stamped numbers ($[100, 4, 200, 1, 3, 2]$):
- To find the longest assembled chain without sorting:
- You dump all links onto a magnetic table (**Hash Set**).
- You pick up link `4`. Does link `3` exist on the table? YES! Put link `4` down immediately—it cannot be the start of a chain!
- You pick up link `1`. Does link `0` exist? NO!
- **Link 1 is a True Chain Head!**
- You walk forward: $1 \to 2 \to 3 \to 4$. Length is $4$!
- By **only starting walks from true heads**, every link is touched at most twice, preventing redundant work and achieving **$\mathcal{O}(N)$ linear time**!

---

## ⚡ 2. The Left-Boundary Shield Formula

$$\text{is\_sequence\_head}(x) \iff (x - 1) \notin \text{num\_set}$$

```python
num_set = set(nums)
max_streak = 0

for num in num_set:
    # Only start if num is the beginning of a sequence
    if num - 1 not in num_set:
        curr = num
        streak = 1
        while curr + 1 in num_set:
            curr += 1
            streak += 1
        max_streak = max(max_streak, streak)
```

---

## ⚠️ 3. Learner Pitfall Archive & Failure Log

```text
Title: Traps in Longest Consecutive Sequence

1. Iterating Over List Instead of Set:
   - Mistake: Writing `for num in nums:` instead of `for num in num_set:`.
   - Why it fails: If nums has 100,000 duplicate 1s, checking `num - 1` executes 100,000 times!
   - Correct: Iterate over `num_set` directly to deduplicate inputs.

2. Omitting the Left Boundary Check:
   - Mistake: Walking `while curr + 1 in num_set:` for every number without checking `num - 1 not in num_set`.
   - Why it fails: For [1, 2, 3, 4, 5], 1 walks 5 times, 2 walks 4 times, 3 walks 3 times -> O(N^2) TLE!
   - Correct: Only walk if `num - 1 not in num_set`.
```
