"""
Problem: Minimum Remove to Make Valid Parentheses (LeetCode #1249)
Difficulty: Medium
Topic: 03_stacks_queues
Subpackage: 03_stacks_queues/code/stack_matching/

Problem Statement:
Given a string 's' of '(', ')' and lowercase English characters.
Your task is to remove the minimum number of parentheses ( '(' or ')', in any positions )
so that the resulting parentheses string is valid and return any valid string.

Formally, a parentheses string is valid if and only if:
1. It is the empty string, contains only lowercase characters, or
2. It can be written as AB (A concatenated with B), where A and B are valid strings, or
3. It can be written as (A), where A is a valid string.

Constraints:
• 1 <= s.length <= 10^5
• s[i] is either '(', ')', or lowercase English letter.
• Time Complexity Target: O(N) linear time.
• Space Complexity Target: O(N) auxiliary space for mutable character list / stack.
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# ==============================================================================
# 🛑 SECTION 1: LEETCODE ENVIRONMENT (DO NOT MODIFY / BUILT-IN)
# ==============================================================================
# LeetCode 1249 operates directly on strings and returns a reconstructed string.
# No custom node or list classes required for this problem.


# ==============================================================================
# 🛑 SECTION 2: LOCAL TEST HARNESS & DIAGNOSTIC VISUALIZERS
# ==============================================================================
def inspect_removal_trace(s: str) -> None:
    """
    Diagnostic visualizer: Inspects character indices to identify which parentheses
    are flagged as invalid for removal.
    """
    table = Table(title=f"Index Removal Inspection Trace for: '{s}'", show_lines=True)
    table.add_column("Index", justify="center", style="cyan", width=8)
    table.add_column("Char", justify="center", style="bold yellow", width=8)
    table.add_column("Category", justify="center", style="magenta", width=14)
    table.add_column("Action / Invariant Status", justify="left", style="white")

    stack_indices = []
    invalid_indices = set()

    for idx, ch in enumerate(s):
        if ch == "(":
            stack_indices.append(idx)
            table.add_row(
                str(idx),
                ch,
                "OPEN BRACKET",
                f"Pushed index {idx} to stack (awaits closer)",
            )
        elif ch == ")":
            if stack_indices:
                matched_idx = stack_indices.pop()
                table.add_row(
                    str(idx),
                    ch,
                    "MATCHING CLOSE",
                    f"Valid match! Neutralizes '(' at index {matched_idx}",
                )
            else:
                invalid_indices.add(idx)
                table.add_row(
                    str(idx),
                    ch,
                    "ORPHAN CLOSE",
                    f"No opener! Flag index {idx} for removal",
                )
        else:
            table.add_row(str(idx), ch, "LETTER", "Passes through untouched")

    while stack_indices:
        unclosed_idx = stack_indices.pop()
        invalid_indices.add(unclosed_idx)

    console.print(table)
    console.print(
        f"[bold red]Total Invalid Indices to Delete:[/bold red] {sorted(list(invalid_indices))}"
    )
    reconstructed = "".join(ch for i, ch in enumerate(s) if i not in invalid_indices)
    console.print(
        f"[bold green]Expected Valid Output Form:[/bold green] '{reconstructed}'\n"
    )


def is_strictly_valid(s: str) -> bool:
    """Helper validator to confirm the learner's output string is structurally valid."""
    balance = 0
    for ch in s:
        if ch == "(":
            balance += 1
        elif ch == ")":
            balance -= 1
            if balance < 0:
                return False
    return balance == 0


# ==============================================================================
# 🎯 SECTION 3: YOUR WORKSPACE (WRITE YOUR SOLUTION HERE)
# ==============================================================================
class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        """
        Removes the minimum number of invalid parentheses to make 's' valid.

        Input:
            s: A string with '(', ')', and lowercase English letters.
        Returns:
            Any valid parentheses string with minimum deletions.

        Architectural Hint / Index-Stack Paradigm:
        1. In Python, strings are immutable. Convert 's' into a mutable list: s_list = list(s).
        2. Use a stack to store the INDICES of unclosed '(' brackets.
        3. Loop through s with enumerate(s):
           - If ch == '(': push its index 'i' onto the stack.
           - If ch == ')':
               - If stack is not empty: pop the matching '(' index.
               - If stack IS empty: this ')' is an orphan! Overwrite s_list[i] = "" (or record index to delete).
        4. After the loop: Any indices remaining in the stack are unclosed '('!
           - Pop each remaining index and overwrite s_list[index] = "".
        5. Return "".join(s_list).
        """
        # 👇 YOUR CODE GOES HERE 👇
        closing_b = ")"
        opening_b = "("
        chars_list = list(s)
        invalid_inx_set: set[int] = set()
        opening_bracket_stack: list[int] = []  # this store only opening brackets inx

        for inx, char in enumerate(chars_list):
            # only process '(' or ')'
            if char is opening_b or char is closing_b:
                # the TOP is '(' and char is ')' !! valid
                if char is closing_b and len(opening_bracket_stack):
                    _O = opening_bracket_stack.pop()
                elif char is opening_b:  # first item '('
                    opening_bracket_stack.append(inx)
                else:  # now the first item ')'
                    invalid_inx_set.add(inx)

        ## the stay openings '(' only add them in the invalid
        if len(opening_bracket_stack):
            while opening_bracket_stack:
                invalid_inx_set.add(opening_bracket_stack.pop())

        for inx, char in enumerate(chars_list):
            chars_list[inx] = "" if inx in invalid_inx_set else char

        return "".join(chars_list)


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    solver = Solution()

    test_cases = [
        # (id, input_string, possible_valid_outputs, description)
        (
            1,
            "lee(t(c)o)de)",
            ["lee(t(c)o)de", "lee(t(c)ode)"],
            "Single orphan closing bracket at end",
        ),
        (2, "a)b(c)d", ["ab(c)d"], "Orphan closing bracket before open bracket"),
        (3, "))((", [""], "All parentheses invalid (all removed, empty result)"),
        (
            4,
            "(a(b(c)d)",
            ["a(b(c)d)", "(ab(c)d)"],
            "Unclosed opening bracket at beginning",
        ),
        (5, "abc", ["abc"], "No parentheses at all (pure letters)"),
        (6, "", [""], "Empty string"),
        (7, "(((", [""], "All opening brackets (all removed)"),
        (8, ")))", [""], "All closing brackets (all removed)"),
        (9, "((a)(b))", ["((a)(b))"], "Already perfectly valid nested letters"),
        (10, ")(a)(", ["(a)"], "Leading closing and trailing opening both removed"),
    ]

    console.print(
        Panel(
            "[bold cyan]🚀 LeetCode #1249: Minimum Remove to Make Valid Parentheses Test Suite[/bold cyan]"
        )
    )

    passed = 0
    for test_id, s, valid_options, desc in test_cases:
        actual = solver.minRemoveToMakeValid(s)
        # Check: 1. Is it one of the expected valid strings? OR 2. Is it strictly valid with equal length?
        is_pass = actual in valid_options or (
            actual is not None
            and is_strictly_valid(actual)
            and len(actual) == len(valid_options[0])
        )
        if is_pass:
            passed += 1
            console.print(
                f"[green]✓ Test {test_id:02d} Passed:[/green] {desc} (Output: '{actual}')"
            )
        else:
            console.print(f"[red]✗ Test {test_id:02d} Failed:[/red] {desc}")
            console.print(f"   [yellow]Input:[/yellow] '{s}'")
            console.print(
                f"   [yellow]Expected one of:[/yellow] {valid_options} | [red]Actual:[/red] '{actual}'"
            )
            inspect_removal_trace(s)

    console.print(f"\n[bold]{passed}/{len(test_cases)} Tests Passed[/bold]")
