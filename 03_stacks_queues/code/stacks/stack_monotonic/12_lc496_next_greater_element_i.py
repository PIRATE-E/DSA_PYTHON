"""
==============================================================================
PROBLEM HEADER & DOCSTRING (LeetCode #496: Next Greater Element I)
==============================================================================
Problem:
    The next greater element of some element x in an array is the first greater
    element that is to the right of x in the same array.

    You are given two distinct 0-indexed integer arrays nums1 and nums2, where
    nums1 is a subset of nums2.

    For each 0 <= i < len(nums1), find the index j such that nums1[i] == nums2[j]
    and determine the next greater element of nums2[j] in nums2. If there is no
    next greater element, then the answer for this query is -1.

    Return an array ans of length len(nums1) such that ans[i] is the next
    greater element as described above.

Constraints:
    * 1 <= nums1.length <= nums2.length <= 1000
    * 0 <= nums1[i], nums2[i] <= 10^4
    * All integers in nums1 and nums2 are unique.
    * All integers in nums1 appear in nums2.

Complexity Target:
    * Time Complexity:  O(N + M) - O(N) to precompute nums2 + O(M) for nums1 lookups
    * Space Complexity: O(N) - Auxiliary hash map and stack holding at most N elements

Architectural Pseudocode & Guided Hints:
    Phase 1: Precompute Next Greater for all elements in nums2
        1. Initialize: next_greater_map = {}
        2. Initialize: stack = []  # Can store VALUES directly because all elements in nums2 are unique!
        3. For each num in nums2:
             while stack and num > stack[-1]:
                 smaller_val = stack.pop()
                 next_greater_map[smaller_val] = num
             stack.append(num)
    Phase 2: Instant O(1) Lookups for nums1
        4. For each x in nums1:
             answer = next_greater_map.get(x, -1)
             result.append(answer)
        5. Return result (or a list comprehension)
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
def render_subset_summary(
    nums1: List[int], nums2: List[int], result: List[int]
) -> None:
    """Renders a Rich visual table displaying the subset query results against nums2."""
    table = Table(
        title="Subset Query Next Greater Element Summary",
        header_style="bold cyan",
        show_lines=True,
    )
    table.add_column("Query (nums1[i])", justify="center", style="bold yellow")
    table.add_column("Position in nums2", justify="center", style="dim")
    table.add_column("Next Greater (Result)", justify="center", style="bold green")

    for i, x in enumerate(nums1):
        pos_in_nums2 = nums2.index(x) if x in nums2 else "N/A"
        res_str = (
            f"[bold green]{result[i]}[/bold green]"
            if result[i] != -1
            else "[dim red]-1 (None)[/dim red]"
        )
        table.add_row(str(x), f"index {pos_in_nums2}", res_str)

    console.print(table)


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (IMPLEMENT YOUR SOLUTION HERE)
# ============================================================================
class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        """
        Finds the next greater element in nums2 for each element in nums1.

        Args:
            nums1: Query array, which is a subset of nums2.
            nums2: Target array containing distinct integers.

        Returns:
            List of integers corresponding to next greater elements for nums1.
        """
        # HINT 1: Do you need to store indices on the stack?
        #         Notice that all values in nums2 are unique and we only need the value itself!
        #         You can store the numbers directly on the stack!
        # HINT 2: In Phase 1, maintain a monotonic decreasing stack over nums2.
        #         When `num > stack[-1]`, pop `smaller_val` and store it in a dictionary:
        #         `next_greater_map[smaller_val] = num`.
        # HINT 3: What about numbers left on the stack after scanning nums2?
        #         They have no greater element to their right!
        #         How can `next_greater_map.get(x, -1)` naturally handle them?
        # HINT 4: In Phase 2, iterate over nums1 and query the map in O(1) time.

        """
        strategy :- 
                    save the mapping of each next greater of nums2 in the dict and then access key on iterating in num1
        """
        greater_stack: list[int] = []  ## stored indices
        num_map: dict[int, int] = dict(
            dict.fromkeys(nums2, -1)
        )  ### set -1 whose not got any greater !!

        print(nums1, nums2)
        print(num_map)

        for inx, num in enumerate(nums2):
            while greater_stack and num > greater_stack[-1]:
                smaller_num = greater_stack.pop()
                # num_map[num] = smaller_inx
                num_map[smaller_num] = num

                print(
                    f"greater=={num} for ****smaller=={smaller_num}",
                    f"****result=={num_map}",
                    f"**greater_stack=={greater_stack}",
                )
            print(f"new greater=={num}")
            greater_stack.append(num)

        print(f"num1=={nums1}")
        print(f"mapping=={num_map}")
        print(f"nums2=={nums2}")
        ## now the mapping of each element to the next greater is done of nums2 access it using num1 each num !!
        for inx, val in enumerate(nums1):
            nums1[inx] = num_map[val]
        print(nums1)
        return nums1


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_benchmark():
    console.print(
        Panel.fit(
            "[bold cyan]LeetCode #496: Next Greater Element I — Test Suite[/bold cyan]",
            border_style="blue",
        )
    )
    solver = Solution()

    test_cases = [
        # Case 1: Standard example from LeetCode
        {
            "nums1": [4, 1, 2],
            "nums2": [1, 3, 4, 2],
            "expected": [-1, 3, -1],
            "description": "Standard Subset Query (Mixed findings and missing)",
        },
        # Case 2: All elements have next greater element
        {
            "nums1": [2, 4],
            "nums2": [1, 2, 3, 4],
            "expected": [3, -1],
            "description": "Partial Subset with Eventual Terminal",
        },
        # Case 3: Strictly decreasing sequence in nums2
        {
            "nums1": [5, 3, 1],
            "nums2": [5, 4, 3, 2, 1],
            "expected": [-1, -1, -1],
            "description": "Strictly Decreasing nums2 (All queries return -1)",
        },
        # Case 4: Strictly increasing sequence in nums2
        {
            "nums1": [1, 2, 3],
            "nums2": [1, 2, 3, 4, 5],
            "expected": [2, 3, 4],
            "description": "Strictly Increasing nums2 (Immediate next neighbor)",
        },
        # Case 5: Single element boundary case
        {
            "nums1": [42],
            "nums2": [42],
            "expected": [-1],
            "description": "Single Element Boundary Case",
        },
        # Case 6: Full subset equality (nums1 == nums2 reversed)
        {
            "nums1": [1, 2, 3],
            "nums2": [3, 2, 1],
            "expected": [-1, -1, -1],
            "description": "Reversed Full Subset",
        },
    ]

    all_passed = True
    for i, test in enumerate(test_cases, 1):
        console.print(
            f"\n[bold yellow]─── Test Case {i}: {test['description']} ───[/bold yellow]"
        )
        nums1 = test["nums1"]
        nums2 = test["nums2"]
        expected = test["expected"]

        actual = solver.nextGreaterElement(list(nums1), list(nums2))
        if actual is not None:
            render_subset_summary(nums1, nums2, actual)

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
            "[bold yellow]⚠️ Benchmark incomplete. Implement Solution.nextGreaterElement() above.[/bold yellow]"
        )


if __name__ == "__main__":
    run_benchmark()
