"""
Problem: LeetCode #525 — Contiguous Array (Equal 0s and 1s)
Difficulty: Medium
Subpackage: 01_arrays_strings/code/array_prefix_sum/

Problem Statement:
Given a binary array nums, return the maximum length of a contiguous subarray with an equal number of 0 and 1.

Constraints:
• 1 <= len(nums) <= 10^5
• nums[i] is either 0 or 1.

Complexity Targets:
• Time Complexity: O(N) linear time (single pass through nums).
• Space Complexity: O(N) auxiliary space (hash map storing earliest seen prefix sum indices).

Benchmark Test Cases:
• Case 1: nums = [0, 1]                   -> Expected Output: 2 (Subarray [0, 1] has one 0 and one 1).
• Case 2: nums = [0, 1, 0]                -> Expected Output: 2 (Subarray [0, 1] or [1, 0] has length 2).
• Case 3: nums = [0, 0, 0, 1, 1, 1]       -> Expected Output: 6 (The entire array has three 0s and three 1s).
• Case 4: nums = [0, 1, 1, 0, 1, 1, 1, 0] -> Expected Output: 4 (Subarray [0, 1, 1, 0] has two 0s and two 1s).
• Case 5: nums = [0, 0, 0]                -> Expected Output: 0 (No subarray with equal 0s and 1s).
"""

from rich.console import Console

cs = Console()
pp = cs.print


def findMaxLength(nums: list[int]) -> int:
    ## convert the whole array to transform of each 0 -> -1 and 1 -> +1
    ## then create prefix_map of the transformed array !! only write the prefix if it is not there already !! to get farrest possible subarray instead of mixing up from middle
    ## check does current_sum - k where k is 0  ***{then formulla becomes current_sum - 0 = current_sum }***
    ## is already in map or not if yes update the max len if it is even far than recorded max len !!

    transform_map = ((v << 1) - 1 for v in nums)
    pp(nums)

    current_sum = 0
    max_len_recorded = 0
    prefix_map = {0: -1}

    for inx, v in enumerate(transform_map):
        if (
            old_current_sum := prefix_map.get((current_sum := current_sum + v), None)
        ) is None:
            ## current sum is not in the hashmap !!
            prefix_map[current_sum] = inx
        else:
            ## there is something which is in the map !! calculate len and compare
            max_len_recorded = max(max_len_recorded, inx - old_current_sum)

    return max_len_recorded


if __name__ == "__main__":
    # Test your implementation
    test_cases = [
        ([0, 1], 2),
        ([0, 1, 0], 2),
        ([0, 0, 0, 1, 1, 1], 6),
        ([0, 1, 1, 0, 1, 1, 1, 0], 4),
        ([0, 0, 0], 0),
        ([9, 9, 6, 0, 6, 6, 9],),
    ]
    for nums, expected in test_cases:
        result = findMaxLength(nums)
        print(f"nums={nums} | Got: {result} | Expected: {expected}")
