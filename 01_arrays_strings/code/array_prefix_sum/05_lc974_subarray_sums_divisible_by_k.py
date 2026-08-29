"""
Problem: LeetCode #974 — Subarray Sums Divisible by K (Modulo Remainder Hashing)
Difficulty: Medium
Subpackage: 01_arrays_strings/code/array_prefix_sum/

Problem Statement:
Given an integer array nums and an integer k, return the number of non-empty subarrays that have a sum divisible by k.
A subarray is a contiguous part of an array.

Constraints:
• 1 <= len(nums) <= 3 * 10^4
• -10^4 <= nums[i] <= 10^4  (NOTE: Negative numbers and zeros are allowed!)
• 2 <= k <= 10^4

Complexity Targets:
• Time Complexity: O(N) linear time (single pass through nums).
• Space Complexity: O(min(N, K)) auxiliary space (hash map storing remainder frequencies, at most K distinct remainders).

Benchmark Test Cases:
• Case 1: nums = [4, 5, 0, -2, -3, 1], k = 5 -> Expected Output: 7
• Case 2: nums = [5], k = 9                  -> Expected Output: 0 (5 is not divisible by 9).
• Case 3: nums = [-1, 2, 9], k = 2           -> Expected Output: 2 (Subarrays [2] and [-1, 2, 9] have sums 2 and 10, divisible by 2).
• Case 4: nums = [0, 0, 0], k = 3            -> Expected Output: 6 (All 6 subarrays sum to 0, which is divisible by 3).
• Case 5: nums = [-5], k = 5                 -> Expected Output: 1 (Subarray [-5] has sum -5, divisible by 5).
"""

from rich.console import Console

cs = Console()
pp = cs.print


def subarraysDivByK(nums: list[int], k: int) -> int:

    pp(nums)
    pp(k)

    ##
    #       formulla :- prefix[j] % k = prefix[i] % k --> means -->  prefix[j] - prefix[i -1] % k = 0  -->> means.  sum of array div by k !!
    #
    # strategy :-   convert the current_sum to the (current_sum % k) and
    #               check does it exists if it exists
    #               :- yes increament the frequency then increament total += frequency of the (current num % k)
    #               :- no update the prefixmap to the (current_sum % k : 1)
    #
    ##

    current_sum = 0
    total_subarr = 0

    prefix_map = {
        0: 1
    }  ## (0%k) ap Ready to walk through the quick concept walkthrough (why base case {0: -1} and length check current_index - earliest_index ≥ 2 solve LeetCode #523)? Ready to walk through the quick concept walkthrough (why base case {0: -1} and length check current_index - earliest_index ≥ 2 solve LeetCode #523)? Ready to walk through the quick concept walkthrough (why base case {0: -1} and length check current_index - earliest_index ≥ 2 solve LeetCode #523)? Ready to walk through the quick concept walkthrough (why base case {0: -1} and length check current_index - earliest_index ≥ 2 solve LeetCode #523)? Ready to walk through the quick concept walkthrough (why base case {0: -1} and length check current_index - earliest_index ≥ 2 solve LeetCode #523)? Ready to walk through the quick concept walkthrough (why base case {0: -1} and length check current_index - earliest_index ≥ 2 solve LeetCode #523)? Ready to walk through the quick concept walkthrough (why base case {0: -1} and length check current_index - earliest_index ≥ 2 solve LeetCode #523)?peared 1 time (0%k=0)

    for inx, num in enumerate(nums):
        current_sum += num
        if (
            remainder_freq := prefix_map.get(current_remainder := current_sum % k)
        ) is not None:
            ## remainder was already there !!
            total_subarr += remainder_freq
            prefix_map[current_remainder] += 1
        else:
            # no remainder for current_sum found
            prefix_map[current_remainder] = 1

        pp(
            f"prefix_map=={prefix_map}****current_remainder==={current_remainder}****previous_remainder_freq==={remainder_freq}"
        )

    return total_subarr


if __name__ == "__main__":
    # Test your implementation
    test_cases = [
        ([4, 5, 0, -2, -3, 1], 5, 7),
        # ([5], 9, 0),
        # ([-1, 2, 9], 2, 2),
        # ([0, 0, 0], 3, 6),
        # ([-5], 5, 1),
    ]
    for nums, k, expected in test_cases:
        result = subarraysDivByK(nums, k)
        print(f"nums={nums}, k={k} | Got: {result} | Expected: {expected}")
