"""
Problem: LeetCode #904 — Fruit Into Baskets
Difficulty: Medium
Subpackage: 01_arrays_strings/code/array_sliding_window/

Problem Statement:
You are visiting a farm that has a single row of fruit trees arranged from left to right.
The trees are represented by an integer array fruits where fruits[i] is the type of fruit the i-th tree produces.

You have only 2 baskets, and each basket can only hold a single type of fruit. There is no limit on the amount of fruit each basket can hold.
Starting from any tree of your choice, you must pick exactly one fruit from every tree (including the start tree) while moving to the right.
The picked fruits must fit in one of your baskets.
If you reach a tree with fruit that cannot fit in your baskets, you must stop.

Given the integer array fruits, return the maximum number of fruits you can pick.
(Equivalently: Return the length of the longest contiguous subarray containing at most 2 distinct integers).

Constraints:
• 1 <= len(fruits) <= 10^5
• 0 <= fruits[i] < len(fruits)

Complexity Targets:
• Time Complexity: O(N) linear time (each fruit tree visited by high once and low at most once).
• Space Complexity: O(1) auxiliary space (hash map stores at most 3 distinct fruit keys at any time).

Benchmark Test Cases:
• Case 1: fruits = [1, 2, 1]          -> Expected Output: 3 (Pick from all 3 trees [1, 2, 1]).
• Case 2: fruits = [0, 1, 2, 2]       -> Expected Output: 3 (Pick from trees [1, 2, 2]).
• Case 3: fruits = [1, 2, 3, 2, 2]    -> Expected Output: 4 (Pick from trees [2, 3, 2, 2]).
• Case 4: fruits = [3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4] -> Expected Output: 5 (Pick from trees [1, 2, 1, 1, 2]).
• Case 5: fruits = [1]                -> Expected Output: 1 (Single tree edge case).
"""

from collections import Counter
from curses import pair_content


def totalFruit(fruits: list[int]) -> int:
    print(fruits)
    low = 0
    high = 0
    max_count = 0

    if len(fruits) == 1:
        return 1

    ###
    buckets_counter = Counter({fruits[high]: 1})  ##
    while high in range(high, len(fruits) - 1):
        high += 1
        buckets_counter[
            fruits[high]
        ] += 1  ## this must be optimal rather update([fruit[high]])

        while len(buckets_counter) > 2:
            print(
                f"low:{low}=={fruits[low]} **** high{high}=={fruits[high]}",
                f"buckets_counter=={buckets_counter}",
            )
            buckets_counter[fruits[low]] -= 1
            if buckets_counter[fruits[low]] == 0:
                buckets_counter.pop(fruits[low])
            low += 1
        max_count = max(max_count, sum(buckets_counter.values()))

    return max_count


if __name__ == "__main__":
    # Test your implementation
    print(totalFruit([3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]))
    print(totalFruit([0]))
