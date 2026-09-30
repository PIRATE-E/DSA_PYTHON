"""
==============================================================================
PROBLEM HEADER & DOCSTRING (LeetCode #42: Trapping Rain Water)
==============================================================================
Problem:
    Given n non-negative integers representing an elevation map where the
    width of each bar is 1, compute how much water it can trap after raining.

Constraints:
    * n == height.length
    * 1 <= n <= 2 * 10^4
    * 0 <= height[i] <= 10^5

Complexity Target:
    * Time Complexity:  O(N) - Each bar index pushed and popped at most once
    * Space Complexity: O(N) - Monotonic Decreasing Stack of indices

Architectural Pseudocode & Guided Hints:
    Phase 1: Understanding Horizontal Layer-by-Layer Trapping
        In this Monotonic Stack approach, we trap water HORIZONTALLY in layers,
        rather than vertically in columns!
        Water can only be trapped if there is a:
        1. Left Wall (a taller bar to the left)
        2. Trough Bottom (a dip / valley floor in between)
        3. Right Wall (an incoming taller bar on the right)

    Phase 2: Monotonic Decreasing Stack Protocol
        1. Maintain an empty stack storing INDICES of bars: `stack = []`.
        2. For each current index `curr_idx` with height `curr_h`:
           While `stack` is not empty and `curr_h > height[stack[-1]]`:
               - A trough bottom has been detected!
               - Pop the bottom: `bottom_idx = stack.pop()`
               - If the stack is now empty, there is NO left wall to hold water!
                 Water spills out to the left -> `break`!
               - The new top of the stack is the LEFT WALL:
                 `left_idx = stack[-1]`
               - Compute:
                 * `bounded_height = min(height[left_idx], curr_h) - height[bottom_idx]`
                 * `distance = curr_idx - left_idx - 1`
                 * `trapped_water += bounded_height * distance`
           Push `curr_idx` onto `stack`.
        3. Return total `trapped_water`.
==============================================================================
"""

from typing import List
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


# ============================================================================
# SECTION 1: DATA CLASS SKELETONS / IMPORTS
# ============================================================================
# (No custom node classes needed for array-based monotonic stack)


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH STATE VISUALIZERS (DO NOT MODIFY)
# ============================================================================
def render_trapping_summary(height: List[int], expected: int, actual: int) -> None:
    """Renders a Rich visual summary comparing expected and actual trapped rain water."""
    table = Table(
        title="Trapping Rain Water Summary",
        header_style="bold cyan",
        show_lines=True,
    )
    table.add_column("Elevation Preview", justify="center", style="bold yellow")
    table.add_column("Total Bars", justify="center", style="dim")
    table.add_column("Expected Water", justify="center", style="bold green")
    table.add_column("Your Trapped Water", justify="center", style="bold magenta")
    table.add_column("Verdict", justify="center")

    preview = str(height[:8]) + ("..." if len(height) > 8 else "")
    verdict = (
        "[bold green]✔ PASS[/bold green]"
        if expected == actual
        else "[bold red]✘ FAIL[/bold red]"
    )
    table.add_row(preview, str(len(height)), str(expected), str(actual), verdict)
    console.print(table)


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (IMPLEMENT YOUR SOLUTION HERE)
# ============================================================================
class Solution:
    def trap(self, height: List[int]) -> int:
        """
        Computes how much water can be trapped after raining using a Monotonic Stack.

        Args:
            height: Elevation map represented as an array of non-negative integers.

        Returns:
            Total units of trapped rain water.
        """
        # TODO: Implement using a Monotonic Decreasing Stack of indices!
        # HINT 1: Use an empty list `stack = []` to store indices.
        # HINT 2: When an incoming bar is taller than the stack top, pop the bottom floor.
        # HINT 3: If the stack is empty after pop, break (no left wall to contain water).
        # HINT 4: Left wall is stack[-1], Right wall is curr_idx.
        # HINT 5: Water = (min(height[left], height[right]) - height[bottom]) * (right - left - 1)

        print([i for i in range(len(height) - 1)])
        print(height)

        decreasing_stack: list[int] = []

        collected_area = 0
        for taller_bar_inx, taller_bar in enumerate(height):
            while decreasing_stack and taller_bar > height[decreasing_stack[-1]]:
                smaller_bar_inx = decreasing_stack.pop()

                ### pop smaller then assume that left of the smaller is kinda taller !!
                # so we calculate the area on the fly by !!
                # min btw left tall and rigth_taller for hieght
                # width is between them !!
                # substract the between sub merged floor height
                # multiply by its width !!
                #
                # break if not found because if no left taller bar there all the water would slip out !!
                #

                if not decreasing_stack:
                    break

                floor_bar_height = height[smaller_bar_inx]
                left_tall_bar_inx = decreasing_stack[-1]

                min_height = min(height[left_tall_bar_inx], taller_bar)
                width = (taller_bar_inx - left_tall_bar_inx) - 1

                ## we have to minus the hight of the bottom floor because that floor is making water to flow upon its head
                ## and because we are maintaining 3 pointer movements only !!
                area_taller = (min_height - floor_bar_height) * width
                collected_area += area_taller

                print(
                    f" ****left taller==={height[left_tall_bar_inx]}:at:{left_tall_bar_inx}",
                    f" ****right taller==={taller_bar}:at:{taller_bar_inx}",
                    f" ****bottom wall==={floor_bar_height}:at:{smaller_bar_inx}",
                    f" **width=={width} **area{area_taller}",
                )

            decreasing_stack.append(taller_bar_inx)

        return collected_area


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_benchmark():
    console.rule("[bold cyan]LeetCode #42: Trapping Rain Water Benchmark[/bold cyan]")

    test_cases = [
        {
            "name": "Standard LeetCode Example 1 (Multiple Basins)",
            "height": [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1],
            "expected": 6,
        },
        {
            "name": "Standard LeetCode Example 2 (Deep Wide Canyon)",
            "height": [4, 2, 0, 3, 2, 5],
            "expected": 9,
        },
        {
            "name": "Strictly Increasing (Water Spills Left)",
            "height": [1, 2, 3, 4, 5],
            "expected": 0,
        },
        {
            "name": "Strictly Decreasing (Water Spills Right)",
            "height": [5, 4, 3, 2, 1],
            "expected": 0,
        },
        {
            "name": "Flat Plateau (Zero Elevation Dips)",
            "height": [3, 3, 3, 3],
            "expected": 0,
        },
        {
            "name": "Single Trough with High Walls",
            "height": [5, 0, 5],
            "expected": 5,
        },
    ]

    all_passed = True
    solution = Solution()

    for idx, tc in enumerate(test_cases, 1):
        console.print(
            f"\n[bold yellow]─── Test Case {idx}: {tc['name']} ───[/bold yellow]"
        )
        actual = solution.trap(list(tc["height"]))
        render_trapping_summary(tc["height"], tc["expected"], actual)

        if actual != tc["expected"]:
            all_passed = False
            console.print(
                Panel(
                    f"[bold red]Mismatch on Test Case {idx}![/bold red]\n"
                    f"Heights:  {tc['height']}\n"
                    f"Expected: {tc['expected']}\n"
                    f"Received: {actual}",
                    title="Diagnostic Failure Panel",
                    border_style="red",
                )
            )

    console.print("\n" + "=" * 50)
    if all_passed:
        console.print(
            "[bold green]🎉 ALL BENCHMARK TEST CASES PASSED! 🎉[/bold green]\n"
        )
    else:
        console.print(
            "[bold red]❌ SOME TEST CASES FAILED. Check the diagnostic panels above. ❌[/bold red]\n"
        )


if __name__ == "__main__":
    run_benchmark()
