"""
==============================================================================
PROBLEM HEADER & DOCSTRING (LeetCode #503: Next Greater Element II)
==============================================================================
Problem:
    Given a circular integer array nums (i.e., the next element of nums[len(nums) - 1]
    is nums[0]), return the next greater number for every element in nums.

    The next greater number of a number x is the first greater number to its
    traversing-order next in the array, which means you could search circularly
    to find its next greater number. If it doesn't exist, return -1 for this number.

Constraints:
    * 1 <= nums.length <= 10^4
    * -10^9 <= nums[i] <= 10^9

Complexity Target:
    * Time Complexity:  O(N) - Linear time via virtual doubling (2N iterations)
    * Space Complexity: O(N) - Auxiliary stack storing at most N indices

Architectural Pseudocode & Guided Hints:
    1. Initialize output array: result = [-1] * n
    2. Initialize stack of indices: stack = []
    3. Loop through virtual doubled stream: for i in range(2 * n):
         actual_inx = i % n
         curr_val = nums[actual_inx]
         # Eviction loop: resolve colder candidates on stack
         while stack and curr_val > nums[stack[-1]]:
             smaller_inx = stack.pop()
             result[smaller_inx] = curr_val
         # Candidate registration: only push during the 1st pass (i < n)!
         if i < n:
             stack.append(actual_inx)
    4. Return result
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
def render_circular_summary(nums: List[int], result: List[int]) -> None:
    """Renders a Rich visual table displaying the circular next greater values."""
    table = Table(
        title="Circular Next Greater Element Summary",
        header_style="bold cyan",
        show_lines=True,
    )
    table.add_column("Index", justify="center", style="dim")
    table.add_column("Value (nums[i])", justify="center", style="bold yellow")
    table.add_column("Next Greater (result[i])", justify="center", style="bold green")

    for i in range(len(nums)):
        res_str = (
            f"[bold green]{result[i]}[/bold green]"
            if result[i] != -1
            else "[dim red]-1 (None)[/dim red]"
        )
        table.add_row(str(i), str(nums[i]), res_str)

    console.print(table)


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (IMPLEMENT YOUR SOLUTION HERE)
# ============================================================================
class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        """
        Finds the next greater element for every element in a circular array.

        Args:
            nums: List of integers representing a circular array.

        Returns:
            List of integers where each position contains the next greater
            element in circular order, or -1 if no greater element exists.
        """
        # HINT 1: How many total elements exist in the array? Let n = len(nums).
        # HINT 2: What should the default value be for elements with no greater neighbor?
        #         Unlike Daily Temperatures (which used 0), here we need -1!
        # HINT 3: Instead of physically duplicating nums (nums + nums), how can you
        #         loop 2 * n times and convert virtual index `i` to the real index?
        #         (Consider using the modulo operator `%`).
        # HINT 4: In the while loop, compare `curr_val` with `nums[stack[-1]]`.
        #         When popping, what do you record in `result[smaller_inx]`?
        #         (Notice: we record the actual value, NOT the distance!).
        # HINT 5: When should you push `actual_inx` into the stack?
        #         Should you push during both passes, or only when `i < n`?

        ### TRYING BEST TO NOT ALLOCATE THE new array or increase the len of it !!

        result = [-1] * len(nums)

        ## for making this work for stack we need linear but we could just repeat all elements to mimic the circular array
        size = len(nums)

        print(nums, result)

        ## store the indices of greater elements appeared !!
        greater_stack: list[int] = []

        curr_inx = 0
        for curr_inx in range(size * 2):
            inx_mod = curr_inx % size
            num = nums[inx_mod]
            while greater_stack and num > nums[greater_stack[-1]]:
                ### that means this num is greater than previous num
                smaller_inx = greater_stack.pop()
                result[smaller_inx] = num

                print(
                    f"greater=={num} for ****smaller=={nums[smaller_inx]}",
                    f"****result=={result}",
                    f"**greater_stack=={greater_stack}",
                )
            print(f"new greater=={num}")

            ## because already it pass the phase of registration him so
            ## registration it again cost the stack as contain ghosts candidates
            if curr_inx < size:
                greater_stack.append(inx_mod)
            curr_inx += 1

        print("final :- ", result)
        return result


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_benchmark():
    console.print(
        Panel.fit(
            "[bold cyan]LeetCode #503: Next Greater Element II — Test Suite[/bold cyan]",
            border_style="blue",
        )
    )
    solver = Solution()

    test_cases = [
        # Case 1: Standard wrap-around (end element resolves to front)
        {
            "nums": [1, 2, 1],
            "expected": [2, -1, 2],
            "description": "Standard Wrap-Around (End element finds front element)",
        },
        # Case 2: Multi-element with single peak
        {
            "nums": [1, 2, 3, 4, 3],
            "expected": [2, 3, 4, -1, 4],
            "description": "Peak with Wrap-Around Resolution for Tail",
        },
        # Case 3: Strictly increasing sequence
        {
            "nums": [1, 2, 3, 4, 5],
            "expected": [2, 3, 4, 5, -1],
            "description": "Strictly Increasing Sequence (Immediate Next Neighbor)",
        },
        # Case 4: Strictly decreasing sequence (All wrap around to index 0)
        {
            "nums": [5, 4, 3, 2, 1],
            "expected": [-1, 5, 5, 5, 5],
            "description": "Strictly Decreasing Sequence (All resolve to maximum at index 0)",
        },
        # Case 5: All elements identical (Zero greater elements)
        {
            "nums": [7, 7, 7, 7],
            "expected": [-1, -1, -1, -1],
            "description": "Plateau / Identical Elements (No strictly greater elements exist)",
        },
        # Case 6: Negative values and mixed signs
        {
            "nums": [-2, -3, -1],
            "expected": [-1, -1, -1],
            "description": "Negative Numbers Array",
        },
    ]

    all_passed = True
    for i, test in enumerate(test_cases, 1):
        console.print(
            f"\n[bold yellow]─── Test Case {i}: {test['description']} ───[/bold yellow]"
        )
        nums = test["nums"]
        expected = test["expected"]

        actual = solver.nextGreaterElements(list(nums))
        if actual is not None:
            render_circular_summary(nums, actual)

        if actual == expected:
            console.print(f"[green]✔ Test Case {i} Passed![/green]")
        else:
            console.print(
                f"[bold red]✘ Test Case {i} FAILED![/bold red]\n"
                f"   Expected: [cyan]{expected}[/cyan]\n"
                f"   Actual:   [red]{actual}[/red]"
            )
            all_passed = False

    console.print("\n" + "=" * 50)
    if all_passed:
        console.print(
            "[bold green]🎉 ALL 6 BENCHMARK TEST CASES PASSED! 🎉[/bold green]"
        )
    else:
        console.print(
            "[bold yellow]⚠️ Benchmark incomplete. Implement Solution.nextGreaterElements() above.[/bold yellow]"
        )


if __name__ == "__main__":
    run_benchmark()
