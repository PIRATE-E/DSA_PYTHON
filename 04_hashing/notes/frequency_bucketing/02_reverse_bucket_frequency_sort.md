# 🗄️ Reverse Bucket Frequency Sort (Top K Elements)

> **Core Identity:** Selecting the Top $K$ most frequent elements in linear $\mathcal{O}(N)$ time by using frequency counts as direct indices into an array of bucket lists, bypassing both $\mathcal{O}(N \log N)$ sorting and $\mathcal{O}(N \log K)$ heaps.  
> **Master Anchor Problem:** LeetCode #347 (Top K Frequent Elements).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Top K Frequent Elements (LeetCode 347)](https://youtu.be/YPTqKIgVk-k)** — Complete explanation of the Bucket Sort approach vs Min-Heap.

---

## 🌍 1. Physical Metaphor: The Podium Tiers

Imagine awarding medals in a race where $N$ runners participated:
- Instead of sorting every runner's score from scratch, you set up podium tiers numbered $0$ to $N$.
- Tier $5$ holds runners who finished $5$ laps. Tier $1$ holds runners who finished $1$ lap.
- To hand out the top $K$ trophies, you walk up to the highest podium tier ($N$) and collect runners as you walk down towards tier $1$.
- The collection finishes in $\mathcal{O}(N)$ linear time!

---

## ⚡ 2. The Algorithmic Architecture

1. **Step 1: Count Frequencies ($\mathcal{O}(N)$):**
   Use `Counter(nums)` to count occurrences of each distinct number.
2. **Step 2: Allocate Reverse Buckets ($\mathcal{O}(N)$):**
   Allocate an array of length $N + 1$ where `buckets[freq]` is an empty list:
   $$\text{buckets} = [[] \text{ for \_ in range}(N + 1)]$$
3. **Step 3: Invert into Buckets ($\mathcal{O}(N)$):**
   $$\text{for num, freq in count.items(): buckets[freq].append(num)}$$
4. **Step 4: Backward Collection ($\mathcal{O}(N)$):**
   Scan `buckets` from $N$ down to $1$, collecting items until $K$ elements are accumulated.

---

## ⚠️ 3. Learner Pitfall Archive & Failure Log

```text
Title: Traps in Reverse Bucket Frequency Sorting

1. Sizing Buckets to Maximum Value Instead of Length:
   - Mistake: `buckets = [[] for _ in range(max(nums))]`.
   - Why it fails: If nums = [1, 10^9], allocating 10^9 lists crashes with MemoryError!
   - Correct: Frequencies can NEVER exceed len(nums). Always size by len(nums) + 1.

2. Collecting Beyond K:
   - Mistake: Appending the entire bucket without checking `len(result) == k`.
   - Why it fails: A bucket might hold multiple numbers, exceeding K items.
   - Correct: Check `if len(result) == k: return result` inside the inner loop.
```
