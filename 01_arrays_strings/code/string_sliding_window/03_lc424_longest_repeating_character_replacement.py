"""
Problem: LeetCode #424 — Longest Repeating Character Replacement
Difficulty: Medium
Subpackage: 01_arrays_strings/code/string_sliding_window/

Problem Statement:
You are given a string s and an integer k. You can choose any character of the string and change it to any other uppercase English character.
You can perform this operation at most k times.

Return the length of the longest substring containing the same letter you can get after performing the above operations.

Constraints:
• 1 <= len(s) <= 10^5
• s consists of only uppercase English letters.
• 0 <= k <= len(s)

Complexity Targets:
• Time Complexity: O(N) linear time (each character processed by high once and low at most once).
• Space Complexity: O(1) auxiliary space (character frequency map contains at most 26 uppercase English letters).

Benchmark Test Cases:
• Case 1: s = "ABAB", k = 2     -> Expected Output: 4 (Replace the two 'A's with two 'B's or vice versa to get "BBBB" or "AAAA").
• Case 2: s = "AABABBA", k = 1  -> Expected Output: 4 (Replace the middle 'A' to form "AABBBBA" -> "BBBB" has length 4, or replace middle 'B' -> "AAAA" has length 4).
• Case 3: s = "AAAA", k = 2     -> Expected Output: 4 (Already all same, no replacements needed).
• Case 4: s = "ABBB", k = 0     -> Expected Output: 3 (No replacements allowed, longest identical contiguous block is "BBB" of length 3).
• Case 5: s = "ABCDE", k = 1    -> Expected Output: 2 (Replace 1 character to get a pair like "AACDE" length 2).
"""

from collections import Counter


def characterReplacement(s: str, k: int) -> int:
    ##NOTE:- starategy find the highest freq in current running window
    #                   substracts with the current len
    #                   evaluate does remaining width would be countered by budget or not
    #                   len(currn_window) - max_freq >= k (so that means that window would be recorded) in max_win_recorded return max_win_recorded
    #                   :- (high - low + 1) - max_freq >= k
    #
    #
    #
    ##

    print(s)
    print(k)

    low = 0
    high = 0

    freq_map: Counter[str] = Counter()
    max_win_recorded_after_replacement = 0
    max_freq_recorded = 0

    while high < len(s):
        freq_map[s[high]] += 1

        # max_freq_char = freq_map.most_common()[0][1] ##  highest frequency count of any char
        # window_buffer = high - low + 1 - max_freq_char # remains char in the window
        max_freq_recorded = max(
            max_freq_recorded, freq_map[s[high]]
        )  ## we just need max freq of any char so just compare with previous max

        # while not (high - low + 1) - freq_map.most_common()[0][1] <= k:
        while not (high - low + 1) - max_freq_recorded <= k:
            ## shrink window upto valid window
            freq_map[s[low]] -= 1
            low += 1

        max_win_recorded_after_replacement = max(
            max_win_recorded_after_replacement, (high - low + 1)
        )
        print(
            f"frequency map {freq_map}",
            f"**** buffer {(high - low + 1) - freq_map.most_common()[0][1]}",
            f"**** low:{low}=={s[low]} **** high{high}=={s[high]}",
            f"**** max win up to now =={max_win_recorded_after_replacement}",
        )
        high += 1
    return max_win_recorded_after_replacement


if __name__ == "__main__":
    # Test your implementation
    test_cases = [
        ("ABAB", 2, 4),
        ("AABABBA", 1, 4),
        ("AAAA", 2, 4),
        ("ABBB", 0, 3),
        ("ABCDE", 1, 2),
    ]
    for s, k, expected in test_cases:
        result = characterReplacement(s, k)
        print(f"s='{s}', k={k} | Got: {result} | Expected: {expected}")
