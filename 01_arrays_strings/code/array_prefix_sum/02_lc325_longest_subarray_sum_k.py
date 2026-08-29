"""
Problem: Longest Subarray with Sum Equals K (LeetCode #325 / Standard Pattern)
Difficulty: Medium
Subpackage: 01_arrays_strings/code/array_prefix_sum/

Problem Statement:
Given an integer array nums and an integer k, return the maximum length of a contiguous subarray that sums to k.
If no such subarray exists, return 0.

Constraints:
• 1 <= len(nums) <= 2 * 10^5
• -10^4 <= nums[i] <= 10^4  (NOTE: Negative numbers and zeros are allowed!)
• -10^9 <= k <= 10^9

Complexity Targets:
• Time Complexity: O(N) linear time (single pass through nums).
• Space Complexity: O(N) auxiliary space (hash map storing earliest seen prefix sum indices).

Benchmark Test Cases:
• Case 1: nums = [1, -1, 5, -2, 3], k = 3 -> Expected Output: 4 (Subarray [1, -1, 5, -2] from index 0 to 3 has sum 3, length 4).
• Case 2: nums = [-2, -1, 2, 1], k = 1    -> Expected Output: 2 (Subarray [-1, 2] from index 1 to 2 has sum 1, length 2).
• Case 3: nums = [1, 2, 3], k = 3         -> Expected Output: 2 (Subarray [1, 2] has length 2, which is longer than [3] of length 1).
• Case 4: nums = [1, 0, 0, 1], k = 0      -> Expected Output: 2 (Subarray [0, 0] from index 1 to 2 has length 2).
• Case 5: nums = [1, 2, 3], k = 10        -> Expected Output: 0 (No subarray sums to 10).
"""

import itertools

from rich.console import Console

cs = Console()
pp = cs.print


def maxSubArrayLen(nums: list[int], k: int) -> int:
    pp(nums)
    pp([v for v in itertools.accumulate(nums)])
    pp(k)

    max_len_recorded: int = 0
    prefix_map = {0: -1}
    current_sum = 0

    for inx, num in enumerate(nums):
        # save the current sum if it is not new !!
        current_sum += num
        if (old_sum_inx := prefix_map.get(current_sum - k)) is not None:
            max_len_recorded = max(max_len_recorded, inx - old_sum_inx)
        prefix_map.setdefault(current_sum, inx)
        pp(
            f"prefix_map==={prefix_map} ****current_sum==={current_sum}",
            f"**** old_sum==={current_sum - k}",
            f"****subarrayLen==={inx - old_sum_inx if old_sum_inx is not None else "old sum not present"}",
            f"****max_len_recorded==={max_len_recorded}",
        )

    return max_len_recorded


if __name__ == "__main__":
    # Test your implementation
    test_cases = [
        ([5], 5, 1),
        ([1, -1, 5, -2, 3], 3, 4),
        ([-2, -1, 2, 1], 1, 2),
        ([1, 2, 3], 3, 2),
        ([1, 0, 0, 1], 0, 2),
        ([1, 2, 3], 10, 0),
    ]
    for nums, k, expected in test_cases:
        result = maxSubArrayLen(nums, k)
        print(
            f"nums={nums}, k={k} | Got: {result} | Expected: {expected} | result : {"pass" if result == expected else "fail"}"
        )
