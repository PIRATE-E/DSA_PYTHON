"""
Problem: LeetCode #3 — Longest Substring Without Repeating Characters
Difficulty: Medium
Subpackage: 01_arrays_strings/code/string_sliding_window/

Problem Statement:
Given a string s, find the length of the longest substring without repeating characters.

Constraints:
• 0 <= len(s) <= 5 * 10^4
• s consists of English letters, digits, symbols, and spaces.

Complexity Targets:
• Time Complexity: O(N) linear time (each character visited at most twice).
• Space Complexity: O(min(N, M)) auxiliary space where M is the character set size.

Benchmark Test Cases:
• Case 1: s = "abcabcbb" -> Expected Output: 3 (The answer is "abc", with the length of 3).
• Case 2: s = "bbbbb"    -> Expected Output: 1 (The answer is "b", with the length of 1).
• Case 3: s = "pwwkew"   -> Expected Output: 3 (The answer is "wke", with the length of 3. Note "pwke" is a subsequence, not a substring).
• Case 4: s = ""         -> Expected Output: 0 (Empty string edge case).
• Case 5: s = "au"       -> Expected Output: 2 (Two distinct characters).
"""


def lengthOfLongestSubstring(s: str) -> int:
    low = 0
    high = 0

    unique = set()
    longest_recorded = 0
    ## i feel to rather write edge cases on the "" (blanks and spaces) i could've just
    s.lstrip()
    print(s)  # lets see

    ### strategy when ever the new high pointer we got do not put in to the
    # set rather just compare that while the high is in the set
    # so we would retract the set from begining and also
    # the window would -= low
    ##

    for high in range(high, len(s)):
        while s[high] in unique:
            print(
                f"low:{low}=={s[low]} **** high{high}=={s[high]}",
                f"cs=={unique}",
            )
            unique.remove(s[low])
            low += 1
        longest_recorded = max(high - low + 1, longest_recorded)
        unique.add(s[high])

    return longest_recorded


if __name__ == "__main__":
    # Test your implementation
    # test_cases = [
    #     ("abcabcbb", 3),
    #     ("bbbbb", 1),
    #     ("pwwkew", 3),
    #     ("", 0),
    #     ("au", 2),
    # ]
    # for s, expected in test_cases:
    #     result = lengthOfLongestSubstring(s)
    #     print(f"s = '{s}' | Got: {result} | Expected: {expected}")

    s = open("tmp_testscase.txt").read()
    print(lengthOfLongestSubstring(s))
