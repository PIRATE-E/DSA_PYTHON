"""
Problem 1: Maximum Sum Subarray of Size K (Fixed Sliding Window)

Pattern: Fixed Sliding Window
Difficulty: Easy
Real-World Hook: Streaming Telemetry / Moving Averages (e.g. Netflix 5-second peak bandwidth monitor)

Given an array of integers `nums` and a positive integer `k`, find the maximum sum
of any contiguous subarray of size `k`.

Examples:
Input: nums = [2, 1, 5, 1, 3, 2], k = 3
Output: 9
Explanation: Subarray [5, 1, 3] has the maximum sum of 9.

Input: nums = [2, 3, 4, 1, 5], k = 2
Output: 7
Explanation: Subarray [3, 4] has the maximum sum of 7.

Time Complexity Goal: O(N)
Space Complexity Goal: O(1)
"""


def max_sub_array_of_size_k(k: int, nums: list[int]) -> int:

    # if the k is provided but the nums are invalid ...
    #
    #
    if len(nums) < k:
        return 0
    ##

    # pointer
    low = 0
    high = k
    ## prime the sliding window first !!
    current_sum = sum(nums[low:high])
    # calculate the max sum as of now !! (for the first window (prime sliding window)'s max)
    max_sum = current_sum

    ## slide window

    for high in range(high, len(nums)):
        low = high - k  ## remove the kth before element of the high (low)
        high = high  ## the new element which got recent entry in the subarray'

        current_sum += nums[high] - nums[high - k]
        max_sum = max(current_sum, max_sum)

    return max_sum


if __name__ == "__main__":
    # Test Case 1
    test1 = max_sub_array_of_size_k(3, [2, 1, 5, 1, 3, 2])
    print(f"Test 1 Output: {test1} | Expected: 9")

    # Test Case 2
    test2 = max_sub_array_of_size_k(2, [2, 3, 4, 1, 5])
    print(f"Test 2 Output: {test2} | Expected: 7")
