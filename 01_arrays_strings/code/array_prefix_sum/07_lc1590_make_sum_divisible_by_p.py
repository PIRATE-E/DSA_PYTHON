"""
Problem: LeetCode #1590 — Make Sum Divisible by P (Shortest Subarray Removal)
Difficulty: Medium
Subpackage: 01_arrays_strings/code/array_prefix_sum/

Problem Statement:
Given an array of positive integers nums and a positive integer p, remove the smallest subarray
(possibly empty) such that the sum of the remaining elements is divisible by p.
It is not allowed to remove the whole array.

Return the length of the smallest subarray that you need to remove, or -1 if it's impossible.
A subarray is defined as a contiguous block of elements in the array.

Constraints:
• 1 <= len(nums) <= 10^5
• 1 <= nums[i] <= 10^9
• 1 <= p <= 10^9

Complexity Targets:
• Time Complexity: O(N) linear time (single pass through nums).
• Space Complexity: O(min(N, P)) auxiliary space (hash map storing latest seen remainder indices).

Key Concept:
• target_rem = sum(nums) % p  (the "excess trash remainder" to remove)
• If target_rem == 0, return 0 immediately (already divisible).
• Lookup formula: needed_rem = (current_rem - target_rem) % p
• Map stores LATEST index (always overwrite) to minimize slice length.
• If min_len >= len(nums), return -1 (cannot remove entire array).

Benchmark Test Cases:
• Case 1: nums = [3, 1, 4, 2], p = 6          -> Expected Output: 1 (Remove [4] at index 2, remaining [3,1,2] sums to 6).
• Case 2: nums = [6, 3, 5, 2], p = 9          -> Expected Output: 2 (Remove [5, 2] at indices 2-3, remaining [6,3] sums to 9).
• Case 3: nums = [1, 2, 3], p = 3             -> Expected Output: 0 (Sum is 6, already divisible by 3).
• Case 4: nums = [1, 2, 3], p = 7             -> Expected Output: -1 (No valid removal makes remaining sum divisible by 7).
• Case 5: nums = [1000000000, 1000000000, 1000000000], p = 3 -> Expected Output: 0 (Sum is 3*10^9, divisible by 3).
"""

from rich.console import Console

cs = Console()
pp = cs.print


def minSubarray(nums: list[int], p: int) -> int:
    pp(nums, "target", p)
    ### derive formula
    # totalsum(nums) % p != 0 that means there is something extra that is not fitting in !! and right proportional !! call it (t_mod)
    # we need to file sum of sub array that equals to that t_mod so we can remove that subarray
    # while calculating current_sum
    # (prefix[j] - prefix[i]) % P = t_mod **(that is the subarray got the remainder of t_mod's same which is making issue remove it )
    # if any (prefix[i] % p) in the  map  = (prefix[j] - t_mod) % p calculate the len !! and put in the shortest_subarr_len
    # well because the prefix[j] - t_mod could be (-ve) ultimate formula is :- (prefix[j] - t_mod + p) % p
    # --> prefix[i] % p == ( prefix[j] - t_mod + p ) % p
    ##
    prefix_rem_map = {0: -1}
    current_sum = 0
    shortest_subarr_len = None
    t_mod = (
        sum(nums) % p
    )  ### target remainder we got from sum nums % p to edentify remaining unwanted remainder

    pp("total remainder ", t_mod)

    if t_mod == 0:
        return 0

    ## there is excess remaining

    for inx, num in enumerate(nums):
        current_sum += num
        current_remainder = current_sum % p
        prev_remainder = (current_sum - t_mod + p) % p

        if (
            prev_inx := prefix_rem_map.get(
                prev_remainder
            )  ## search for that derived prev_remainder
        ) is not None:
            # that means the prefix_inx[i] % p is already there !!
            # calculate len
            excess_sub_len = inx - prev_inx
            if shortest_subarr_len and shortest_subarr_len > excess_sub_len:
                shortest_subarr_len = excess_sub_len
            if not shortest_subarr_len:
                shortest_subarr_len = excess_sub_len
        pp(
            f"prefix_map=={prefix_rem_map}***prev_remainder==={prev_remainder}****current_remainder==={current_remainder}****prev_remainder_inx==={prev_inx}****current_inx==={inx}",
            f"****current_sum==={current_sum}****shortest_subarr_len==={shortest_subarr_len}",
        )
        prefix_rem_map[(current_remainder)] = (
            inx  ## store only remainder of current_sum
        )

    if not shortest_subarr_len:
        return -1
    else:
        return shortest_subarr_len if shortest_subarr_len < len(nums) else -1


if __name__ == "__main__":
    # Test your implementation
    test_cases = [
        ([3, 1, 4, 2], 6, 1),
        ([6, 3, 5, 2], 9, 2),
        ([1, 2, 3], 3, 0),
        ([1, 2, 3], 7, -1),
        ([1000000000, 1000000000, 1000000000], 3, 0),
    ]
    for nums, p, expected in test_cases:
        result = minSubarray(nums, p)
        print(
            f"nums={nums}, p={p} | Got: {result} | Expected: {expected} | {"pass" if result == expected else "fail"}"
        )
