"""
Problem: LeetCode #1124 — Longest Well-Performing Interval (Majority Domination)
Difficulty: Medium
Subpackage: 01_arrays_strings/code/array_prefix_sum/

Problem Statement:
We are given hours, a list of the number of hours worked per day for a given employee.
A day is considered to be a "tiring day" if and only if the number of hours worked is (hours[i] > 8).
A "well-performing interval" is an interval of days on which the number of tiring days is strictly larger than the number of non-tiring days.

Return the length of the longest well-performing interval. If no such interval exists, return 0.

Constraints:
• 1 <= len(hours) <= 10^4
• 0 <= hours[i] <= 16

Complexity Targets:
• Time Complexity: O(N) linear time (single pass through hours).
• Space Complexity: O(N) auxiliary space (hash map storing earliest seen prefix sum indices).

Benchmark Test Cases:
• Case 1: hours = [9, 9, 6, 0, 6, 6, 9] -> Expected Output: 3 (Subarray [9, 9, 6] has two tiring days and one non-tiring day).
• Case 2: hours = [6, 6, 6]             -> Expected Output: 0 (No interval has more tiring days than non-tiring days).
• Case 3: hours = [9, 9, 9]             -> Expected Output: 3 (The entire array has three tiring days and zero non-tiring days).
• Case 4: hours = [6, 9, 9]             -> Expected Output: 3 (The entire array [6, 9, 9] has two tiring days and one non-tiring day).
• Case 5: hours = [6, 6, 9]             -> Expected Output: 1 (The single day [9] at index 2 has one tiring day and zero non-tiring days).
"""

from rich.console import Console

cs = Console()
pp = cs.print


def longestWPI(hours: list[int]) -> int:
    pp(hours)

    current_sum = 0
    transform_map = (1 if v > 8 else -1 for v in hours)
    max_len_recorded = 0

    prefix_map = {0: -1}

    for inx, t in enumerate(transform_map):
        ## if the current sum is +ve so that means simple we can just update the max len because the whole array from start or mid upto now is actually positive
        if (current_sum := current_sum + t) > 0:
            max_len_recorded = max(
                max_len_recorded, inx + 1
            )  # that means from 0 point to i (1-based len [thas why +1]) is actually postive !!
            continue

        # the current sum is (-ve) check last hope of does it may be bounced back from even deep (-ve) so it means there is any (+ve) in between
        # thats simply means !! current_sum -1
        if (old_current_sum := prefix_map.get(current_sum - 1)) is not None:
            ## some thing is here !!
            # we got that the current sum was actually bounced back from the (-ve) of old_current_sum
            # so the len of that positive subarray would be inx - old_current_sum
            max_len_recorded = max(max_len_recorded, inx - old_current_sum)

        else:  # that means the current sum is (-ve) and it never bounced back !!! so that is whole negative array !!
            _ = prefix_map.setdefault(
                current_sum, inx
            )  ## overwrite current_sum only first occurrence of it

    return max_len_recorded


if __name__ == "__main__":
    # Test your implementation
    test_cases = [
        ([9, 9, 6, 0, 6, 6, 9], 3),
        ([6, 6, 6], 0),
        ([9, 9, 9], 3),
        ([6, 9, 9], 3),
        ([6, 6, 9], 1),
    ]
    for hours, expected in test_cases:
        result = longestWPI(hours)
        print(f"hours={hours} | Got: {result} | Expected: {expected}")
