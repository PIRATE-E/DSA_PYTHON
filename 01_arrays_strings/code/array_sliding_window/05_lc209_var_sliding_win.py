"""
  Given an array of positive integers nums and a positive integer target,
  return the minimal length of a contiguous subarray (an unbroken sequential slice of elements) whose sum is greater than or equal
  to target. If no such subarray exists in the input array, return 0.

    For Shortest Window problems, expand the right pointer to accumulate sum,
    and run an inner while loop that contracts the left pointer as long as current_sum >= target, capturing the minimum length on
│   each valid step.
• Constraints:
    • 1 ≤ target ≤ 10⁹
    • 1 ≤ len(nums) ≤ 10⁵
    • 1 ≤ nums [i] ≤ 10⁴ (All elements are strictly positive implies monotonicity is guaranteed).
• Complexity Targets:
    • Time Complexity: O(N) linear time (each element is processed at most twice).
    • Space Complexity: O(1) auxiliary space (only pointer and sum variables).
• Benchmark Test Cases:
    • Case 1: target = 7, nums = [2, 3, 1, 2, 4, 3] → Expected Output: 2 (Subarray [4, 3]).
    • Case 2: target = 4, nums = [1, 4, 4] → Expected Output: 1 (Subarray [4]).
    • Case 3: target = 11, nums = [1, 1, 1, 1, 1, 1, 1, 1] → Expected Output: 0 (Total sum is only 8).
"""


def minSubArrayLen(target: int, nums: list[int]) -> int:
    low = 0
    high = 0

    current_window_sum = 0
    smallest_window_sum = float("inf")

    print(nums, target)

    for high in range(high, len(nums)):
        current_window_sum += nums[high]
        while current_window_sum >= target:
            smallest_window_sum = min((high - low + 1), smallest_window_sum)
            print(
                f"low:{low}=={nums[low]} **** high{high}=={nums[high]}",
                f"cws=={current_window_sum}",
            )
            current_window_sum -= nums[low]
            low += 1

    if isinstance(smallest_window_sum, float):
        smallest_window_sum = 0

    return smallest_window_sum


if __name__ == "__main__":
    print(minSubArrayLen(target=7, nums=[2, 3, 1, 2, 4, 3]))
