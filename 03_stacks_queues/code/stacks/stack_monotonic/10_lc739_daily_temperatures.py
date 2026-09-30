"""
Problem: LeetCode #739 - Daily Temperatures
URL: https://leetcode.com/problems/daily-temperatures/
Difficulty: Medium
Category: Stacks & Queues (Topic 3)
Archetype: Archetype 3A (Monotonic Stack / Next Greater Element)

Problem Statement:
Given an array of integers `temperatures` represents the daily temperatures, return an
array `answer` such that `answer[i]` is the number of days you have to wait after the
`i-th` day to get a warmer temperature. If there is no future day for which this is
possible, keep `answer[i] == 0` instead.

Constraints:
- 1 <= temperatures.length <= 10^5
- 30 <= temperatures[i] <= 100

Complexity Targets:
- Time: O(N) single linear scan. Each index is pushed and popped at most once.
- Space: O(N) auxiliary space to store un-resolved day indices on the stack.
"""

from typing import List, Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

# ============================================================================
# SECTION 1: DATA CLASS SKELETONS (DO NOT MODIFY)
# ============================================================================
# No custom node classes required for array-backed monotonic stack problems.


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH STATE VISUALIZERS (DO NOT MODIFY)
# ============================================================================
def render_temperature_summary(
    temperatures: List[int], answer: Optional[List[int]]
) -> None:
    """
    Renders an ASCII / Rich inspection table comparing temperatures and wait days.
    """
    table = Table(
        title="Daily Temperatures Monotonic Trace Summary", border_style="cyan"
    )
    table.add_column("Day (Index)", style="bold yellow", justify="center")
    table.add_column("Temperature", style="green", justify="center")
    table.add_column("Days to Warmer (Answer)", style="bold magenta", justify="center")

    for i in range(min(len(temperatures), 10)):  # Display up to 10 for clean output
        ans_val = answer[i] if answer and i < len(answer) else "None"
        table.add_row(str(i), f"{temperatures[i]}°", str(ans_val))

    if len(temperatures) > 10:
        table.add_row("...", "...", "...")

    console.print(table)


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (IMPLEMENT YOUR SOLUTION HERE)
# ============================================================================
class Solution:
    """
    Finds the number of days until a warmer temperature using a Monotonic Decreasing Stack.

    ARCHITECTURAL DESIGN & INVARIANTS:
    ----------------------------------
    1. What is a Monotonic Stack?
       - A stack that maintains its elements in strictly sorted order (either increasing or decreasing).
       - For "Next Warmer / Greater Day", we maintain a MONOTONIC DECREASING STACK.
       - As long as temperatures decrease or stay equal, days wait patiently on the stack.

    2. What to Store on the Stack?
       - Always store INDICES (day index `i`), not just temperature values!
       - Storing index `i` gives you two pieces of information for free:
         * The temperature: `temperatures[i]`
         * The distance/span: `current_day - prev_day`

    3. The Eviction / Resolution Invariant:
       - Initialize `res = [0] * len(temperatures)`
       - As you iterate with `curr_day, curr_temp in enumerate(temperatures)`:
         * While stack is not empty AND `curr_temp > temperatures[stack[-1]]`:
           - The current warmer day resolves the colder day waiting on top of the stack!
           - Pop `prev_day = stack.pop()`
           - Record the day gap in the answer array:
             `res[prev_day] = curr_day - prev_day`
         * Once all strictly colder days are popped and resolved, push `curr_day` onto the stack!

    4. Default Unresolved Days:
       - Days that never see a warmer day remain `0` in `res` because they were never popped!

    5. Why is this O(N) Linear Time?
       - Despite the `while` loop inside the `for` loop, each index is pushed ONCE and popped AT MOST ONCE.
       - Total stack operations = at most 2N = O(N) time!
    """

    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """
        Calculates the waiting days until a warmer temperature for every day.
        """
        # TODO: Implement using a monotonic decreasing index stack
        #
        # strategy store the inx to the decreasing only stack and compare the curr_temp like curr_temp > temperature[decreasing_stack_inx[-1]]
        # and if it is true that means below all the inx of decreasing_stack_inx are now got greater which is (curr_temp) !!
        #

        if not temperatures:
            return []

        result: list[int] = []

        decreasing_stack_inx: list[int] = []
        result = [0] * len(temperatures)
        print(temperatures, result)

        for curr_inx, curr_temp in enumerate(temperatures):

            ## append in the decreasing if not decreasing
            ## or decreasing is there but curr_temp < TOP
            ##NOTE: redundant because last line no 21 would work fine ... this cost expensive if check and memory leaks because of twice append and twice pop in few condition
            # if not decreasing_stack_inx or (
            #     decreasing_stack_inx
            #     and curr_temp < temperatures[decreasing_stack_inx[-1]]
            # ):
            #     decreasing_stack_inx.append(curr_inx)
            #
            while (
                decreasing_stack_inx
                and curr_temp > temperatures[decreasing_stack_inx[-1]]
            ):
                ### curr_temp is greater of all the elements of the decreasing_stack_inx
                smaller_inx = decreasing_stack_inx.pop()
                result[smaller_inx] = curr_inx - smaller_inx
                print(
                    f"cold day=={temperatures[smaller_inx]} for ****warmer day=={curr_temp}",
                    f"****result=={result}",
                    f"**decreasing_stack=={decreasing_stack_inx}",
                )
            ## this needs to done to append because now all decreasing_stack_inx are got their greater
            ## but we have to add curr_temp to find its greater in next !!
            decreasing_stack_inx.append(curr_inx)

            ## after the full

        print("remained ", end="")
        print([temperatures[v] for v in decreasing_stack_inx])

        while decreasing_stack_inx:
            result[decreasing_stack_inx.pop()] = 0
        return result


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_benchmark():
    console.print(
        Panel.fit(
            "[bold cyan]LeetCode #739: Daily Temperatures — Test Suite[/bold cyan]",
            border_style="blue",
        )
    )
    solver = Solution()

    test_cases = [
        # Case 1: Standard multi-peaked sequence
        {
            "temps": [73, 74, 75, 71, 69, 72, 76, 73],
            "expected": [1, 1, 4, 2, 1, 1, 0, 0],
            "description": "Standard Multi-Peaked Sequence",
        },
        # Case 2: Strictly increasing sequence
        {
            "temps": [30, 40, 50, 60],
            "expected": [1, 1, 1, 0],
            "description": "Strictly Increasing Sequence (Immediate Next-Day Warmer)",
        },
        # Case 3: Small strictly increasing
        {
            "temps": [30, 60, 90],
            "expected": [1, 1, 0],
            "description": "Short Strictly Increasing Sequence",
        },
        # Case 4: Strictly decreasing sequence (Zero warmer days)
        {
            "temps": [90, 80, 70, 60],
            "expected": [0, 0, 0, 0],
            "description": "Strictly Decreasing Sequence (No Future Warmer Days)",
        },
        # Case 5: Plateau / Equal temperatures
        {
            "temps": [70, 70, 70, 75],
            "expected": [3, 2, 1, 0],
            "description": "Plateau with Eventual Warmer Day",
        },
        # Case 6: Single element array
        {"temps": [55], "expected": [0], "description": "Single Element Boundary Case"},
    ]

    all_passed = True
    for i, test in enumerate(test_cases, 1):
        console.print(
            f"\n[bold yellow]─── Test Case {i}: {test['description']} ───[/bold yellow]"
        )
        temps = test["temps"]
        expected = test["expected"]

        actual = solver.dailyTemperatures(temps)
        render_temperature_summary(temps, actual)

        if actual == expected:
            console.print(f"[green]✔ Test Case {i} Passed![/green]")
        else:
            console.print(
                f"[bold red]✘ Test Case {i} FAILED![/bold red] Expected [cyan]{expected}[/cyan], got [red]{actual}[/red]"
            )
            all_passed = False

    console.print("\n" + "=" * 50)
    if all_passed:
        console.print(
            "[bold green]🎉 ALL 6 BENCHMARK TEST CASES PASSED! 🎉[/bold green]"
        )
    else:
        console.print(
            "[bold red]❌ SOME TEST CASES FAILED. Review your monotonic eviction invariant and day-gap calculation![/bold red]"
        )
    console.print("=" * 50)


if __name__ == "__main__":
    run_benchmark()
