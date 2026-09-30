"""
Problem: LeetCode #394 - Decode String
URL: https://leetcode.com/problems/decode-string/
Difficulty: Medium
Category: Stacks & Queues (Topic 3)
Archetype: Archetype 2B (Nested State Decoding / Context Stashing Stack)

Problem Statement:
Given an encoded string, return its decoded string.

The encoding rule is: `k[encoded_string]`, where the `encoded_string` inside the square
brackets is being repeated exactly `k` times. Note that `k` is guaranteed to be a positive integer.

You may assume that the input string is always valid; there are no extra white spaces,
square brackets are well-formed, etc. Furthermore, you may assume that the original data
does not contain any digits and that digits are only for those repeat numbers, `k`.
For example, there will not be input like `3a` or `2[4]`.

Constraints:
- 1 <= s.length <= 30
- s consists of lowercase English letters, digits, and square brackets '[]'.
- All the integers in s are in the range [1, 300].

Complexity Targets:
- Time: O(M) where M is the length of the decoded output string.
- Space: O(M) auxiliary stack space to stash nested string states and multipliers.
"""

from ipaddress import collapse_addresses
from shlex import join
from typing import List, Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

# ============================================================================
# SECTION 1: DATA CLASS SKELETONS (DO NOT MODIFY)
# ============================================================================
# No custom node classes required for array-backed string parsing.


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH STATE VISUALIZERS (DO NOT MODIFY)
# ============================================================================
def render_decode_summary(encoded_input: str, decoded_output: Optional[str]) -> None:
    """
    Renders an ASCII / Rich inspection summary panel for the decoded string result.
    """
    panel = Panel(
        f"[bold yellow]Encoded Input:[/bold yellow]  {encoded_input}\n"
        f"[bold green]Decoded Result:[/bold green] {decoded_output}",
        title="String Decoding Execution Summary",
        border_style="cyan",
    )
    console.print(panel)


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (IMPLEMENT YOUR SOLUTION HERE)
# ============================================================================
class Solution:
    """
    Decodes strings encoded with repeat multipliers using a Context Stashing Stack.

    ARCHITECTURAL DESIGN & INVARIANTS:
    ----------------------------------
    1. Active Context Tracking:
       - Maintain two active state variables during linear traversal:
         * `current_str`: Accumulates characters of the current nesting level.
         * `current_k`:   Accumulates the multi-digit repetition multiplier.

    2. Handling Multi-Digit Multipliers:
       - Digits arrive as individual characters (e.g., "1", "0", "0" for 100).
       - When `char.isdigit()`:
         * Accumulate into `current_k = current_k * 10 + int(char)`

    3. The Context Stashing Dance (Open Bracket '['):
       - When `char == '['`:
         * You are descending one level deeper into a nested context!
         * Stash your current world onto the stack: `stack.append((current_str, current_k))`
         * Reset `current_str = ""` and `current_k = 0` for the fresh inner scope.

    4. The Context Unfolding Dance (Close Bracket ']'):
       - When `char == ']'`:
         * You have finished reading the inner scope (`current_str`).
         * Pop the parent world from the stack: `prev_str, k = stack.pop()`
         * Reconstruct the active string by appending the multiplied inner block:
           `current_str = prev_str + (k * current_str)`

    5. Regular Characters:
       - When `char.isalpha()`:
         * Simply append to `current_str`: `current_str += char`

    6. Final Result:
       - When the string scan completes, `current_str` holds the fully expanded decoded string!
    """

    def decodeString(self, s: str) -> str:
        """
        Decodes the string s and returns the fully expanded string.


        Step-by-Step Trace for: "3[a2[c]]"  ➔  Expected Output: "accaccacc"
        =============================================================================

        Token | Action                                     | Stack State           | Active Variables
        -----------------------------------------------------------------------------------------------------
        '3'   | Accumulate digit: k = 3                   | [ ]                   | str = "", k = 3
        '['   | Push (str, k) -> Push ("", 3); Reset!     | [ ("", 3) ]           | str = "", k = 0
        'a'   | Append char 'a'                           | [ ("", 3) ]           | str = "a", k = 0
        '2'   | Accumulate digit: k = 2                   | [ ("", 3) ]           | str = "a", k = 2
        '['   | Push (str, k) -> Push ("a", 2); Reset!    | [ ("", 3), ("a", 2) ] | str = "", k = 0
        'c'   | Append char 'c'                           | [ ("", 3), ("a", 2) ] | str = "c", k = 0
        -----------------------------------------------------------------------------------------------------
        ']'   | Pop ("a", 2)!                             | [ ("", 3) ]           | str = "a" + 2 * "c"
            | Inner block expanded to "acc"             |                       |     = "acc"
        -----------------------------------------------------------------------------------------------------
        ']'   | Pop ("", 3)!                              | [ ]                   | str = "" + 3 * "acc"
            | Outer block expanded to "accaccacc"       |                       |     = "accaccacc"
        -----------------------------------------------------------------------------------------------------
        End of string scan: Return current_str ➔ "accaccacc"
        """
        # TODO: Implement using an active context stack

        open_br = "["
        close_br = "]"

        stream_input = list(
            s
        )  # this is not the Accumulated string this is streaming str !!

        collected_string: list[str] = []
        collected_num = 0

        back_str_num_stack: list[tuple[int, str]] = []

        for inx, char in enumerate(stream_input):
            if char.isdigit():
                ## this is digit so accumulate the number if so !!
                collected_num = collected_num * 10 + int(char)

            elif char == open_br:
                ### nested decoding required push all the current of the collected_string and collected_num to back stack !!
                back_str_num_stack.append((collected_num, "".join(collected_string)))
                ## empty (reset) the current string and the num to make them work for new nested encoded input !!
                collected_num = 0
                collected_string.clear()  ## clear the current state for accept the nested on

            elif char == close_br:
                ## the brackets are closed now you have to perform the decoding of collected (string and num) from the back_str_num_stack !!
                ## and store them into the current string !!
                if item := back_str_num_stack.pop():
                    old_num = item[0]
                    old_str = item[1]

                    ## now convert the collected string to the string to actually perform the
                    ## multiply !! which looks like that !!

                    ##
                    ## we have done a2[c] = acc
                    ## [a2] was (old_num, old_str) and [c] is the (collected_string), (collected_num = 0 for here )
                    current_curated_str = "".join(
                        collected_string
                    )  ## convert it back to str
                    collected_string.clear()  ## clear the stack because now whole combination is being pushed at once because of ']'
                    collected_string = list(old_str + (old_num * current_curated_str))

            elif char.isalpha():
                collected_string.append(char)

        return "".join(collected_string)


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_benchmark():
    console.print(
        Panel.fit(
            "[bold cyan]LeetCode #394: Decode String — Test Suite[/bold cyan]",
            border_style="blue",
        )
    )
    solver = Solution()

    test_cases = [
        # Case 1: Sequential bracket repetitions
        {
            "encoded": "3[a]2[bc]",
            "expected": "aaabcbc",
            "description": "Sequential Bracket Blocks (3[a] then 2[bc])",
        },
        # Case 2: Nested bracket repetitions
        {
            "encoded": "3[a2[c]]",
            "expected": "accaccacc",
            "description": "Nested Multiplier Blocks (3[a + 2[c]])",
        },
        # Case 3: Mixed characters and multiple repeat blocks
        {
            "encoded": "2[abc]3[cd]ef",
            "expected": "abcabccdcdcdef",
            "description": "Prefix, Repeated Blocks, and Trailing Plain Text",
        },
        # Case 4: Multi-digit multiplier (k >= 10)
        {
            "encoded": "10[a]",
            "expected": "aaaaaaaaaa",
            "description": "Multi-Digit Multiplier Base Case (10[a])",
        },
        # Case 5: Deep multi-level nesting
        {
            "encoded": "2[2[y]pq]4[q]",
            "expected": "yypqyypqqqqq",
            "description": "Deep Nested Hierarchy with Postfix Repeats",
        },
        # Case 6: Pure characters with zero brackets
        {
            "encoded": "leetcode",
            "expected": "leetcode",
            "description": "Zero Brackets Edge Case",
        },
    ]

    all_passed = True
    for i, test in enumerate(test_cases, 1):
        console.print(
            f"\n[bold yellow]─── Test Case {i}: {test['description']} ───[/bold yellow]"
        )
        encoded = test["encoded"]
        expected = test["expected"]

        actual = solver.decodeString(encoded)
        render_decode_summary(encoded, actual)

        if actual == expected:
            console.print(
                f"[green]✔ Test Case {i} Passed! (Length: {len(actual) if actual else 0})[/green]"
            )
        else:
            console.print(
                f"[bold red]✘ Test Case {i} FAILED![/bold red] Expected [cyan]'{expected}'[/cyan], got [red]'{actual}'[/red]"
            )
            all_passed = False

    console.print("\n" + "=" * 50)
    if all_passed:
        console.print(
            "[bold green]🎉 ALL 6 BENCHMARK TEST CASES PASSED! 🎉[/bold green]"
        )
    else:
        console.print(
            "[bold red]❌ SOME TEST CASES FAILED. Review your stack context stashing and multiplier accumulation![/bold red]"
        )
    console.print("=" * 50)


if __name__ == "__main__":
    run_benchmark()
