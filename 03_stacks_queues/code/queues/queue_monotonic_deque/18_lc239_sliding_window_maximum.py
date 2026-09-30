"""
==============================================================================
PROBLEM HEADER & DOCSTRING (LeetCode #239: Sliding Window Maximum)
==============================================================================
Problem:
    You are given an array of integers nums, and there is a sliding window of
    size k which moves from the very left of the array to the very right. You
    can only see the k numbers in the window. Each time the sliding window
    moves right by one position, return the maximum value in the current window.

    Return an array of the max values for each window position from left to right.

Constraints:
    * 1 <= nums.length <= 10^5
    * -10^4 <= nums[i] <= 10^4
    * 1 <= k <= nums.length

Complexity Targets:
    * Time Complexity:  O(N) linear time (each index pushed & popped at most once)
    * Space Complexity: O(K) memory for the monotonic deque holding candidate indices

Architectural Invariants & Guided Hints:
    Phase 1: Why Store Indices, NOT Values?
        - We need to know when an element has fallen OUT of the sliding window.
        - The current window spans [i - k + 1, i].
        - If deque[0] < i - k + 1, the oldest maximum has expired -> popleft().

    Phase 2: The "Younger & Stronger" Monotonic Elimination Invariant:
        - When a new element nums[i] arrives at index i:
        - Any element currently in the back of the deque (deque[-1]) that is
          LESS THAN OR EQUAL to nums[i] can NEVER be the maximum again.
          Why? nums[i] is greater/equal, and because it is newer (younger),
          it will stay in the sliding window longer than the older element!
        - Pop from the back: while deque and nums[deque[-1]] <= nums[i]: deque.pop()

    Phase 3: Recording Window Maximum:
        - The largest element in the current window is ALWAYS nums[deque[0]].
        - Start appending to the result list once the first window is complete:
          if i >= k - 1: result.append(nums[deque[0]])
==============================================================================
"""

import sys
from collections import deque
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


# ============================================================================
# SECTION 1: DATA CLASS SKELETONS (DO NOT MODIFY)
# ============================================================================
# (No custom node classes needed; standard collections.deque is used)


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH STATE VISUALIZERS (DO NOT MODIFY)
# ============================================================================


def visualize_sliding_window_deque(
    nums: list[int],
    k: int,
    current_i: int,
    window_start: int,
    dq_indices: list[int],
    current_max: int | None,
) -> None:
    """
    Renders an ASCII diagram and state table showing the current array window,
    the monotonic deque candidate indices, and the current maximum.
    """
    console.print(
        f"\n[bold cyan]▶ Processing Index i = {current_i} (Value = {nums[current_i]}):[/bold cyan]"
    )

    # Construct visual array representation with window brackets
    arr_repr: list[str] = []
    for idx, val in enumerate(nums):
        if idx == window_start and idx == current_i:
            arr_repr.append(f"[bold yellow][{val}][/bold yellow]")
        elif idx == window_start:
            arr_repr.append(f"[bold yellow][{val}[/bold yellow]")
        elif idx == current_i:
            arr_repr.append(f"[bold yellow]{val}][/bold yellow]")
        elif window_start <= idx <= current_i:
            arr_repr.append(f"[yellow]{val}[/yellow]")
        else:
            arr_repr.append(f"[dim]{val}[/dim]")

    console.print(f"  [cyan]Array Window:[/cyan] {' '.join(arr_repr)}")

    # Table of deque candidates
    table = Table(
        title="Monotonic Deque State (Indices & Values)",
        show_header=True,
        header_style="bold magenta",
    )
    table.add_column("Deque Position", justify="center", style="dim")
    table.add_column("Array Index", justify="center")
    table.add_column("Array Value", justify="center")
    table.add_column("Role In Window", justify="center")

    if not dq_indices:
        table.add_row("--", "--", "--", "Empty Deque")
    else:
        for pos, idx in enumerate(dq_indices):
            pos_label = (
                "Front (Current Max)"
                if pos == 0
                else (
                    "Rear (Newest Candidate)"
                    if pos == len(dq_indices) - 1
                    else "Candidate"
                )
            )
            table.add_row(
                str(pos), str(idx), str(nums[idx]), f"[green]{pos_label}[/green]"
            )

    console.print(table)
    if current_max is not None:
        console.print(
            f"  [bold green]✔ Window Max:[/bold green] [bold white]{current_max}[/bold white]\n"
        )


def render_failure_panel(
    suite_name: str,
    test_case_desc: str,
    nums: list[int],
    k: int,
    expected: list[int],
    actual: list[int],
) -> None:
    """Renders a detailed failure diagnostic diff panel."""
    diff_table = Table(show_header=True, header_style="bold red")
    diff_table.add_column("Dimension", style="bold")
    diff_table.add_column("Value / Details", style="yellow")

    diff_table.add_row("Failing Test Suite", suite_name)
    diff_table.add_row("Test Case", test_case_desc)
    diff_table.add_row("Input nums", str(nums))
    diff_table.add_row("Window Size k", str(k))
    diff_table.add_row("Expected Result", str(expected))
    diff_table.add_row("Actual Return Value", str(actual))

    console.print(
        Panel(
            diff_table,
            title=f"[bold red]❌ TEST FAILURE: {test_case_desc}[/bold red]",
            border_style="red",
        )
    )


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (STUDENT IMPLEMENTS LOGIC HERE)
# ============================================================================


class Solution:
    """
    LeetCode #239: Sliding Window Maximum.
    Maintains a monotonic decreasing double-ended queue storing candidate indices.
    """

    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        """
        Returns the maximum in every sliding window of size k moving from left to right.

        Constraints:
            1 <= nums.length <= 10^5
            -10^4 <= nums[i] <= 10^4
            1 <= k <= nums.length
        """
        print(nums)

        result: list[int] = []
        decreasing_dequeue: deque[int] = deque()  ## indexes
        ## ^^
        ## decreasing_dequeue got strong on front !! and also younger at front !!
        ## all candidate inserted from tail !! but !!
        ## evicts from tail to weeker than curr num !!
        ## evicts from head to stronger but older than (window size) k !! ((inx - k) + 1)

        ## for every operation of append or evicts update the result for the front !!
        for inx, num in enumerate(nums):
            ## for the first element no opeation !!
            if not decreasing_dequeue:
                decreasing_dequeue.append(inx)
                if k <= 1:  ## only insert first element if the (window size) k is 1 !!
                    result.append(nums[decreasing_dequeue[0]])
                continue
            ## compare the index evicts the older for making the window correct k size !!
            if decreasing_dequeue[0] < ((inx - k) + 1):
                _strong_old = decreasing_dequeue.popleft()
                print(
                    f"****evicts week==={nums[_strong_old]}:at:{_strong_old} ****curr==={num}:at:{inx} ****deque==={decreasing_dequeue} ****result==={result}"
                )
            ## evicts the weeker ones !!
            while decreasing_dequeue and nums[decreasing_dequeue[-1]] < num:
                _weak = decreasing_dequeue.pop()
                print(
                    f"****evicts week==={nums[_weak]}:at:{_weak} ****curr==={num}:at:{inx} ****deque==={decreasing_dequeue} ****result==={result}"
                )
            ## insert the current num after every eviction got happened !! to form the strong and new at HEAD
            decreasing_dequeue.append(inx)
            if inx >= k - 1:  ## update the result after well formed first window !!
                result.append(nums[decreasing_dequeue[0]])

        return result


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================


def run_test_suite_1() -> bool:
    """Canonical LeetCode Sequence: nums = [1,3,-1,-3,5,3,6,7], k = 3."""
    console.print(
        "[bold yellow]─── Test Suite 1: Canonical LeetCode Sequence ───[/bold yellow]"
    )
    sol = Solution()
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    expected = [3, 3, 5, 5, 6, 7]

    try:
        actual = sol.maxSlidingWindow(nums, k)
    except Exception as e:
        console.print(f"[bold red]Exception in Suite 1: {e}[/bold red]")
        return False

    if actual != expected:
        render_failure_panel(
            "Canonical Sequence", "Standard Array Window", nums, k, expected, actual
        )
        return False

    console.print("[bold green]✔ Suite 1 Passed Canonical Sequence![/bold green]\n")
    return True


def run_test_suite_2() -> bool:
    """Single Element & k=1 Boundary Invariants."""
    console.print(
        "[bold yellow]─── Test Suite 2: Single Element & k=1 Invariants ───[/bold yellow]"
    )
    sol = Solution()
    cases = [
        ([1], 1, [1], "Single Element Array"),
        ([7, 2, 4], 1, [7, 2, 4], "k=1 (Every element is its own max)"),
        ([1, -1], 2, [1], "Window spans entire array"),
    ]

    for nums, k, expected, desc in cases:
        try:
            actual = sol.maxSlidingWindow(nums, k)
        except Exception as e:
            console.print(f"[bold red]Exception in Suite 2 ({desc}): {e}[/bold red]")
            return False

        if actual != expected:
            render_failure_panel("Boundary Invariants", desc, nums, k, expected, actual)
            return False

    console.print("[bold green]✔ Suite 2 Passed All 3 Boundary Cases![/bold green]\n")
    return True


def run_test_suite_3() -> bool:
    """Strictly Monotonic Sequences (Increasing vs Decreasing)."""
    console.print(
        "[bold yellow]─── Test Suite 3: Strictly Monotonic Sequences ───[/bold yellow]"
    )
    sol = Solution()
    cases = [
        (
            [9, 8, 7, 6, 5, 4],
            3,
            [9, 8, 7, 6],
            "Strictly Decreasing (Front element always dominates)",
        ),
        (
            [1, 2, 3, 4, 5, 6],
            3,
            [3, 4, 5, 6],
            "Strictly Increasing (Rear element always evicts all)",
        ),
    ]

    for nums, k, expected, desc in cases:
        try:
            actual = sol.maxSlidingWindow(nums, k)
        except Exception as e:
            console.print(f"[bold red]Exception in Suite 3 ({desc}): {e}[/bold red]")
            return False

        if actual != expected:
            render_failure_panel("Monotonic Sequences", desc, nums, k, expected, actual)
            return False

    console.print("[bold green]✔ Suite 3 Passed Monotonic Sequences![/bold green]\n")
    return True


def run_test_suite_4() -> bool:
    """Duplicates & Negative Extremes."""
    console.print(
        "[bold yellow]─── Test Suite 4: Duplicates & Negative Extremes ───[/bold yellow]"
    )
    sol = Solution()
    cases = [
        ([4, 4, 4, 4], 2, [4, 4, 4], "All Identical Elements"),
        (
            [-7, -8, -7, 5, 7, 1, 6, 0],
            4,
            [5, 7, 7, 7, 7],
            "Negative and Positive Mixed",
        ),
    ]

    for nums, k, expected, desc in cases:
        try:
            actual = sol.maxSlidingWindow(nums, k)
        except Exception as e:
            console.print(f"[bold red]Exception in Suite 4 ({desc}): {e}[/bold red]")
            return False

        if actual != expected:
            render_failure_panel(
                "Duplicates & Negatives", desc, nums, k, expected, actual
            )
            return False

    console.print(
        "[bold green]✔ Suite 4 Passed All Duplicate & Negative Cases![/bold green]\n"
    )
    return True


def main() -> None:
    """Interactive benchmark test runner."""
    console.print(
        Panel(
            "[bold cyan]LeetCode #239: Sliding Window Maximum — Interactive Benchmark[/bold cyan]\n"
            "[dim]Validates monotonic deque index tracking, bidirectional pruning, and O(N) runtime[/dim]",
            border_style="cyan",
        )
    )

    suites = [
        ("Canonical LeetCode Sequence", run_test_suite_1),
        ("Single Element & k=1 Invariants", run_test_suite_2),
        ("Strictly Monotonic Sequences", run_test_suite_3),
        ("Duplicates & Negative Extremes", run_test_suite_4),
    ]

    all_passed = True
    summary_table = Table(
        title="Benchmark Test Suite Summary", show_header=True, header_style="bold blue"
    )
    summary_table.add_column("Suite #", justify="center", style="bold")
    summary_table.add_column("Test Suite Name", justify="left")
    summary_table.add_column("Status", justify="center")

    for idx, (name, runner) in enumerate(suites, start=1):
        passed = runner()
        if passed:
            summary_table.add_row(str(idx), name, "[bold green]PASS[/bold green]")
        else:
            summary_table.add_row(str(idx), name, "[bold red]FAIL[/bold red]")
            all_passed = False

    console.print(summary_table)

    if all_passed:
        console.print(
            "\n[bold green]============================================================[/bold green]"
        )
        console.print(
            "[bold green]🎉 ALL 4 BENCHMARK SUITES PASSED! READY FOR LEETCODE SUBMISSION! 🎉[/bold green]"
        )
        console.print(
            "[bold green]============================================================[/bold green]\n"
        )
    else:
        console.print(
            "\n[bold red]============================================================[/bold red]"
        )
        console.print(
            "[bold red]❌ SOME SUITES FAILED. PLEASE REVIEW THE FAILURE PANELS ABOVE. ❌[/bold red]"
        )
        console.print(
            "[bold red]============================================================[/bold red]\n"
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
