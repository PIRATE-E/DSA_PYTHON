"""
Problem: LeetCode #523 — Continuous Subarray Sum (Modulo Length Validation)
Difficulty: Medium
Subpackage: 01_arrays_strings/code/array_prefix_sum/

Problem Statement:
Given an integer array nums and an integer k, return true if nums has a good subarray, or false otherwise.

A good subarray is a subarray where:
• its length is at least two (len >= 2), and
• the sum of the elements of the subarray is a multiple of k.

Note:
• A subarray is a contiguous part of the array.
• An integer x is a multiple of k if there exists an integer n such that x = n * k. 0 is always a multiple of k.

Constraints:
• 1 <= len(nums) <= 10^5
• 0 <= nums[i] <= 10^9
• 1 <= k <= 2^31 - 1

Complexity Targets:
• Time Complexity: O(N) linear time (single pass through nums).
• Space Complexity: O(min(N, K)) auxiliary space (hash map storing earliest seen remainder indices).

Benchmark Test Cases:
• Case 1: nums = [23, 2, 4, 6, 7], k = 6  -> Expected Output: True (Subarray [2, 4] has sum 6, length 2).
• Case 2: nums = [23, 2, 6, 4, 7], k = 6  -> Expected Output: True (Subarray [23, 2, 6, 4, 7] has sum 42, length 5).
• Case 3: nums = [23, 2, 6, 4, 7], k = 13 -> Expected Output: False (No subarray of length >= 2 sums to a multiple of 13).
• Case 4: nums = [5, 0, 0, 0], k = 3      -> Expected Output: True (Subarray [0, 0] has sum 0, length 2).
• Case 5: nums = [6], k = 6               -> Expected Output: False (Single element [6] has length 1, but length must be >= 2).
"""

from rich.console import Console

cs = Console()
pp = cs.print


def checkSubarraySum(nums: list[int], k: int) -> bool:
    """
    calculate remainder put in {0:-1} format to find the actual diff between the previous occured remainder up to now using inx - (prev_remainder_inx - 1)
    """
    pp(nums, k)

    current_sum = 0
    prefix_map = {0: -1}

    for inx, num in enumerate(nums):
        current_sum += num
        if (
            prev_remainder_inx := prefix_map.get(current_remainder := (current_sum % k))
        ) is not None:
            # remainder already present !! get its len !!
            pp(
                f"prefix_map=={prefix_map}****current_remainder==={current_remainder}****prev_remainder_inx==={prev_remainder_inx}"
            )

            if inx - prev_remainder_inx >= 2:
                return True
        else:
            # remainder is not there
            prefix_map[current_remainder] = inx
    return False


if __name__ == "__main__":
    # Test your implementation
    test_cases = [
        ([23, 2, 4, 6, 7], 6, True),
        ([23, 2, 6, 4, 7], 6, True),
        ([23, 2, 6, 4, 7], 13, False),
        ([5, 0, 0, 0], 3, True),
        ([6], 6, False),
    ]
    for nums, k, expected in test_cases:
        result = checkSubarraySum(nums, k)
        print(f"nums={nums}, k={k} | Got: {result} | Expected: {expected}")
