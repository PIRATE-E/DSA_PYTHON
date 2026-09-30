"""
==============================================================================
PROBLEM HEADER & DOCSTRING (LeetCode #84: Largest Rectangle in Histogram)
==============================================================================
Problem:
    Given an array of integers heights representing the histogram's bar height
    where the width of each bar is 1, return the area of the largest rectangle
    in the histogram.

Constraints:
    * 1 <= heights.length <= 10^5
    * 0 <= heights[i] <= 10^4

Complexity Target:
    * Time Complexity:  O(N) - Each bar index pushed and popped at most once
    * Space Complexity: O(N) - Monotonic stack holding indices

Architectural Pseudocode & Guided Hints:
    Phase 1: Recognizing the Boundary Invariant
        For any bar at index `i` with height `H = heights[i]`:
        What is the widest rectangle where `H` is the bottleneck (minimum height)?
        It extends left to the first bar strictly shorter than `H` (Left Boundary `L`).
        It extends right to the first bar strictly shorter than `H` (Right Boundary `R`).
        Width = R - L - 1
        Area  = H * Width

    Phase 2: Monotonic Increasing Stack Protocol
        1. Maintain a stack storing INDICES of bars in strictly increasing order of height.
        2. When scanning from left to right:
           If current bar `heights[i]` is LESS THAN `heights[stack[-1]]`:
               - The incoming bar at index `i` is the RIGHT BOUNDARY (`R = i`)
                 for the taller bar on top of the stack!
               - Pop the top bar: `h = heights[stack.pop()]`
               - What is its LEFT BOUNDARY (`L`)?
                 The element currently on top of the stack after popping!
                 If the stack is now empty, it means `h` was smaller than or equal
                 to all elements to its left, so `L = -1`.
               - Compute: `width = i - L - 1`
               - Update `max_area = max(max_area, h * width)`
               - Repeat while stack is non-empty and current bar is shorter!
           Push current index `i` onto the stack.

    Phase 3: The Sentinel Technique (Guaranteed Stack Flush)
        3. What happens to bars remaining on the stack after the array is finished?
           They had no smaller bar to their right, meaning their right boundary is `N`!
           PRO TIP: You can append a virtual height `0` to the end of heights
           (e.g., iterate through `range(len(heights) + 1)` using `curr_h = heights[i] if i < len(heights) else 0`).
           Since all heights >= 0, a final height `0` will automatically evict every
           remaining element and cleanly calculate their areas with `R = len(heights)`!
==============================================================================
"""

from typing import List

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# ============================================================================
# SECTION 1: DATA CLASS SKELETONS / IMPORTS
# ============================================================================
# (No custom node classes needed for array-based monotonic stack)


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH STATE VISUALIZERS (DO NOT MODIFY)
# ============================================================================
def render_histogram_summary(heights: List[int], expected: int, actual: int) -> None:
    """Renders a Rich visual summary comparing the expected and actual max rectangle area."""
    table = Table(
        title="Histogram Max Rectangle Area Summary",
        header_style="bold cyan",
        show_lines=True,
    )
    table.add_column("Input Heights Preview", justify="center", style="bold yellow")
    table.add_column("Array Length", justify="center", style="dim")
    table.add_column("Expected Area", justify="center", style="bold green")
    table.add_column("Your Area", justify="center", style="bold magenta")
    table.add_column("Verdict", justify="center")

    preview = str(heights[:8]) + ("..." if len(heights) > 8 else "")
    verdict = (
        "[bold green]✔ PASS[/bold green]"
        if expected == actual
        else "[bold red]✘ FAIL[/bold red]"
    )
    table.add_row(preview, str(len(heights)), str(expected), str(actual), verdict)
    console.print(table)


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (IMPLEMENT YOUR SOLUTION HERE)
# ============================================================================
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        """
        Calculates the area of the largest rectangle in the given histogram.

        Args:
            heights: Array of integers representing the height of bars with width 1.

        Returns:
            The maximum area among all possible contiguous rectangles.
        """
        # TODO: Implement using a Monotonic Increasing Stack of indices!
        # HINT 1: Use an empty list `stack = []` to store bar indices.
        # HINT 2: Traverse from i = 0 up to len(heights) (inclusive).
        # HINT 3: When i == len(heights), treat the incoming height as 0 (the sentinel).
        """
        monotonic stack 
        maintain the taller stack !! 
        when smaller arrives it means naturally that taller could only fill upto that !! 
        start from where ? they got started from the index the got inserted which is (i-1)
        upto where ? the current index where the smaller arrives !! 
        """

        print(heights)

        max_area = 0
        increasing_stack: list[int] = []  ## indices

        heights.append(
            0
        )  ## to make the entire chocked strictly Decreasing to flush away !!
        for right_small_inx, right_small_bar in enumerate(heights):
            while increasing_stack and right_small_bar < heights[increasing_stack[-1]]:
                tall_bar_inx = increasing_stack.pop()

                print(
                    f"next_small_bar==={right_small_bar}",
                    f"****popped tall_bar==={heights[tall_bar_inx]}",
                    f"****increasing_stack==={[heights[v] for v  in increasing_stack]}",
                )

                ## to get previous smaller we need to just look for the stack !!
                left_smaller_bar_inx = increasing_stack[-1] if increasing_stack else -1
                width = (right_small_inx - left_smaller_bar_inx) - 1
                height = heights[tall_bar_inx]

                area = height * width
                max_area = max(area, max_area)
                print(
                    f"****tall_bar=={height}:at:{tall_bar_inx}--to--{right_small_bar}:at:{right_small_inx} ****width==={width}",
                    f"****area==={area} ****max_area==={max_area}",
                )
            increasing_stack.append(right_small_inx)
        return max_area


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_benchmark():
    console.rule(
        "[bold cyan]LeetCode #84: Largest Rectangle in Histogram Benchmark[/bold cyan]"
    )

    test_cases = [
        {
            "name": "Standard LeetCode Example 1",
            "heights": [2, 1, 5, 6, 2, 3],
            "expected": 10,
        },
        {
            "name": "Standard LeetCode Example 2 (Two Equal Bars)",
            "heights": [2, 4],
            "expected": 4,
        },
        {
            "name": "Strictly Increasing Heights (Cascade at the Sentinel)",
            "heights": [1, 2, 3, 4, 5],
            "expected": 9,  # bars 3,4,5 with height 3 -> 3 * 3 = 9
        },
        {
            "name": "Strictly Decreasing Heights (Evictions on every step)",
            "heights": [5, 4, 3, 2, 1],
            "expected": 9,  # bars 5,4,3 with height 3 -> 3 * 3 = 9
        },
        {
            "name": "All Bars Uniform Height",
            "heights": [2, 2, 2, 2, 2],
            "expected": 10,  # 2 * 5 = 10
        },
        {
            "name": "Single Bar Boundary Case",
            "heights": [7],
            "expected": 7,
        },
    ]

    all_passed = True
    solution = Solution()

    for idx, tc in enumerate(test_cases, 1):
        console.print(
            f"\n[bold yellow]─── Test Case {idx}: {tc['name']} ───[/bold yellow]"
        )
        actual = solution.largestRectangleArea(list(tc["heights"]))
        render_histogram_summary(tc["heights"], tc["expected"], actual)

        if actual != tc["expected"]:
            all_passed = False
            console.print(
                Panel(
                    f"[bold red]Mismatch on Test Case {idx}![/bold red]\n"
                    f"Heights:  {tc['heights']}\n"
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
