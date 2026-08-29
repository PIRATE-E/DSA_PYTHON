"""
Problem: LeetCode #76 — Minimum Window Substring
Difficulty: Hard
Subpackage: 01_arrays_strings/code/string_sliding_window/

Problem Statement:
Given two strings s and t of lengths m and n respectively, return the minimum window substring
of s such that every character in t (including duplicates) is included in the window.
If there is no such substring, return the empty string "".

The testcases will be generated such that the answer is unique.

Constraints:
• m == len(s), n == len(t)
• 1 <= m, n <= 10^5
• s and t consist of uppercase and lowercase English letters.

Complexity Targets:
• Time Complexity: O(m + n) linear time (building target frequency map + each character visited at most twice).
• Space Complexity: O(m + n) auxiliary space for frequency dictionaries (capped at O(1) if bounded by 52 English letters).

Benchmark Test Cases:
• Case 1: s = "ADOBECODEBANC", t = "ABC" -> Expected Output: "BANC" (Contains 'A', 'B', 'C' in length 4).
• Case 2: s = "a", t = "a"               -> Expected Output: "a" (Exact single-character match).
• Case 3: s = "a", t = "aa"              -> Expected Output: "" (Cannot satisfy two 'a's with only one 'a').
• Case 4: s = "ab", t = "b"              -> Expected Output: "b".
• Case 5: s = "cabwefgewcwaefgcf", t = "cae" -> Expected Output: "cwae".
"""

from collections import Counter, deque


def minWindow(s: str, t: str) -> str:

    print(s)
    print(t)
    low = 0
    high = 0

    target_counter = Counter(t)
    current_counter = Counter(dict.fromkeys(t, 0))
    print(f"target_counter==={target_counter} **** current_counter==={current_counter}")
    ## increase high upto not all current_counter = > 1
    #

    smallest_window: deque[None | int] = deque([None, None], maxlen=2)
    #
    if len(t) > len(s):
        return ""

    for high in range(high, len(s)):
        current_counter[s[high]] += 1

        # NOTE: issue is it is checking that does the window got atleast every key(char) of target or not but may be the value of the key would be demanded to 2-3(bublicate key also required to be in the window) so it needs to account that also
        while all(
            current_counter[target_key] >= target_counter[target_key]
            for target_key in target_counter
        ):
            ## that means current widow now is contains the t !!

            # record the window then shrink the window (evict the low)
            # if (
            #     all(smallest_window)
            #     and smallest_window[1] - smallest_window[0] > high - low
            # ):
            #     smallest_window.extend([low, high])
            # else:
            #     smallest_window.extend([low, high])
            if not any(v is None for v in smallest_window):
                # v could be 0 but not None
                if smallest_window[1] - smallest_window[0] > high - low:
                    smallest_window.extend([low, high])
            else:
                smallest_window.extend([low, high])
            print(
                f"low:{low}=={s[low]} **** high{high}=={s[high]}",
                f"smallest_window=={[*smallest_window]}",
                f"tracker=={current_counter}",
            )

            current_counter[s[low]] -= 1
            low += 1

    if any(v is None for v in smallest_window):
        return ""

    return s[smallest_window[0] : smallest_window[1] + 1]


if __name__ == "__main__":
    # Test your implementation
    # print(minWindow("a", "a"))
    test_cases = [
        ("ADOBECODEBANC", "ABC", "BANC"),
        ("a", "a", "a"),
        ("a", "aa", ""),
        ("ab", "b", "b"),
        ("cabwefgewcwaefgcf", "cae", "cwae"),
        ("abc", "d", ""),
        ("aaaaaaaaaaaabbbbbcdd", "abcdd", "abbbbbcdd"),
    ]
    x = 0
    for s, t, expected in test_cases:
        x += 1
        result = minWindow(s, t)
        print(
            f"test case ({x})s='{s}', t='{t}' | Got: '{result}' | Expected: '{expected}' status {'pass' if result == expected else 'fail'}",
            f"\n{"-"*30}",
        )
