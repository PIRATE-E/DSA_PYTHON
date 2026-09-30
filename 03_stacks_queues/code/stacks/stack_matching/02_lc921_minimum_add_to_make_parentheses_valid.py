"""
Problem: Minimum Add to Make Parentheses Valid (LeetCode #921)
Difficulty: Medium (often rated Easy-Medium)
Topic: 03_stacks_queues
Subpackage: 03_stacks_queues/code/stack_matching/

Problem Statement:
A parentheses string is valid if and only if:
1. It is the empty string,
2. It can be written as AB (A concatenated with B), where A and B are valid strings, or
3. It can be written as (A), where A is a valid string.

You are given a parentheses string 's'. In one move, you can insert a parenthesis
at any position of the string.
For example, if s = "()))", you can insert an opening parenthesis to make "(()))"
or a closing parenthesis to make "())))".

Return the minimum number of parentheses insertions required to make 's' valid.

Constraints:
• 1 <= s.length <= 1000
• s[i] is either '(' or ')'.
• Time Complexity Target: O(N) single pass.
• Space Complexity Target: O(1) optimal auxiliary space (or O(N) with an auxiliary stack).
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# ==============================================================================
# 🛑 SECTION 1: LEETCODE ENVIRONMENT (DO NOT MODIFY / BUILT-IN)
# ==============================================================================
# LeetCode 921 operates directly on strings and returns an integer.
# No custom node or list classes required for this problem.


# ==============================================================================
# 🛑 SECTION 2: LOCAL TEST HARNESS & DIAGNOSTIC VISUALIZERS
# ==============================================================================
def inspect_min_add_trace(s: str) -> None:
    """
    Diagnostic visualizer: Inspects parentheses flow to contrast unclosed openers vs orphan closers.
    """
    table = Table(title=f"Balance Inspection Trace for: '{s}'", show_lines=True)
    table.add_column("Step", justify="center", style="cyan", width=6)
    table.add_column("Char", justify="center", style="bold yellow", width=8)
    table.add_column("Current Nature", justify="center", style="magenta", width=16)
    table.add_column("Analytical State / Deficit", justify="left", style="white")

    open_count = 0
    orphan_close = 0
    for idx, ch in enumerate(s):
        if ch == "(":
            open_count += 1
            table.add_row(
                str(idx + 1),
                ch,
                "OPENING",
                f"Opener pending match. Active open count = {open_count}",
            )
        elif ch == ")":
            if open_count > 0:
                open_count -= 1
                table.add_row(
                    str(idx + 1),
                    ch,
                    "MATCHING CLOSE",
                    f"Satisfies open '('. Remaining open count = {open_count}",
                )
            else:
                orphan_close += 1
                table.add_row(
                    str(idx + 1),
                    ch,
                    "ORPHAN CLOSE",
                    f"No opener available! Deficit closer recorded. Orphan closers = {orphan_close}",
                )

    console.print(table)
    console.print(
        f"[bold yellow]Analysis Summary:[/bold yellow] Orphan Closers = [red]{orphan_close}[/red] | "
        f"Unclosed Openers = [red]{open_count}[/red] | "
        f"Total Additions Needed = [green]{orphan_close + open_count}[/green]\n"
    )


# ==============================================================================
# 🎯 SECTION 3: YOUR WORKSPACE (WRITE YOUR SOLUTION HERE)
# ==============================================================================
class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        """
        Calculates the minimum number of parentheses insertions to make 's' valid.

        Input:
            s: A string containing only '(' and ')'
        Returns:
            The minimum integer count of parentheses to insert.

        Architectural Hint / Two Approaches:
        1. Stack Approach (O(N) space):
           - Push '(' onto stack.
           - When ')' arrives: if stack has '(', pop it. Otherwise push ')' onto stack.
           - Return len(stack) at the end.
        2. Counter / Balance Approach (O(1) optimal space):
           - Track two independent counters:
             a) 'unmatched_open': Number of '(' awaiting a partner.
             b) 'unmatched_close': Number of ')' that arrived without any '(' to match them.
           - What is the total answer in terms of these two counters?
        """
        # 👇 YOUR CODE GOES HERE 👇
        ### stack Approache because learning stack !!

        # open_mapping: dict[str, str] = {"(": ")"}
        # close_mapping: dict[str, str] = {")": "("}

        open_b = "("
        close_b = ")"

        string_stack: list[str] = []

        for upcomming_bracket in s:
            ## if the len is 0 why to waste time to match !!
            if not len(string_stack):
                string_stack.append(upcomming_bracket)
                continue

            # match the OPEN and CLOSE now
            if upcomming_bracket is close_b and string_stack[-1] is open_b:
                ## that means ['(',')'] so pop the TOP
                _O = string_stack.pop()
            else:
                ## that means this is either :- [')','('] or [')', ')'] or ['(', '(']
                string_stack.append(upcomming_bracket)

        return len(string_stack)


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    solver = Solution()

    test_cases = [
        # (id, input_string, expected_output, description)
        (1, "())", 1, "Single orphan closing bracket at end"),
        (2, "(((", 3, "All opening brackets (3 unclosed openers)"),
        (3, "()", 0, "Already perfectly balanced single pair"),
        (4, "()))((", 4, "Two orphan closers followed by two unclosed openers"),
        (5, ")", 1, "Single orphan closing bracket"),
        (6, "(", 1, "Single orphan opening bracket"),
        (7, ")))(", 4, "Three orphan closers followed by one unclosed opener"),
        (8, "(((((((((())))))))))", 0, "Deeply nested balanced brackets"),
        (9, "()()()", 0, "Consecutive balanced pairs"),
        (10, ")))(((", 6, "All closers followed by all openers (maximum deficit)"),
    ]

    console.print(
        Panel(
            "[bold cyan]🚀 LeetCode #921: Minimum Add to Make Parentheses Valid Test Suite[/bold cyan]"
        )
    )

    passed = 0
    for test_id, s, expected, desc in test_cases:
        actual = solver.minAddToMakeValid(s)
        is_pass = actual == expected
        if is_pass:
            passed += 1
            console.print(
                f"[green]✓ Test {test_id:02d} Passed:[/green] {desc} (Input: '{s}')"
            )
        else:
            console.print(f"[red]✗ Test {test_id:02d} Failed:[/red] {desc}")
            console.print(f"   [yellow]Input:[/yellow] '{s}'")
            console.print(
                f"   [yellow]Expected:[/yellow] {expected} | [red]Actual:[/red] {actual}"
            )
            inspect_min_add_trace(s)

    console.print(f"\n[bold]{passed}/{len(test_cases)} Tests Passed[/bold]")
