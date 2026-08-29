"""
Problem: LeetCode #560 — Subarray Sum Equals K
Difficulty: Medium
Subpackage: 01_arrays_strings/code/array_prefix_sum/

Problem Statement:
Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.
A subarray is a contiguous non-empty sequence of elements within an array.

Constraints:
• 1 <= len(nums) <= 2 * 10^4
• -1000 <= nums[i] <= 1000  (NOTE: Negative numbers are allowed! Sliding window is INVALID).
• -10^7 <= k <= 10^7

Complexity Targets:
• Time Complexity: O(N) linear time (single pass through nums).
• Space Complexity: O(N) auxiliary space (hash map storing prefix sum frequencies).

Benchmark Test Cases:
• Case 1: nums = [1, 1, 1], k = 2       -> Expected Output: 2 (Subarrays [1, 1] at index 0..1 and 1..2).
• Case 2: nums = [1, 2, 3], k = 3       -> Expected Output: 2 (Subarrays [1, 2] and [3]).
• Case 3: nums = [1, -1, 1, 1, 1, 1], k = 3 -> Expected Output: 3 (Handles negative numbers and multiple matching windows).
• Case 4: nums = [3, 4, 7, 2, -3, 1, 4, 2], k = 7 -> Expected Output: 4.
• Case 5: nums = [1], k = 0             -> Expected Output: 0.
"""

from collections import Counter


def subarraySum(nums: list[int], k: int) -> int:
    print(nums)
    print(k)

    count = 0
    current_sum = 0
    prefix_sum = {0: 1}

    for inx, num in enumerate(nums):
        current_sum += num
        old_any_sum = current_sum - k

        if _ := prefix_sum.get(old_any_sum, 0):
            print(
                f"prefix==={prefix_sum}**** current_sum==={current_sum}**** old_any_sum==={old_any_sum}"
            )
            count += _  ## just add the freq of the old sum count we got !!
        prefix_sum[current_sum] = prefix_sum.get(current_sum, 0) + 1

    return count


if __name__ == "__main__":
    # Test your implementation
    test_cases = [
        ([1, -1, 1, -1, 3], 3, 3),
        ([1, 1, 1], 2, 2),
        ([1, 2, 3], 3, 2),
        ([1, 2, -2, 1], 1, 4),
        ([1, -1, 1, 1, 1, 1], 3, 3),
        ([3, 4, 7, 2, -3, 1, 4, 2], 7, 4),
        ([1], 0, 0),
    ]
    for nums, k, expected in test_cases:
        result = subarraySum(nums, k)
        print(f"nums={nums}, k={k} | Got: {result} | Expected: {expected}")
        # input("")
