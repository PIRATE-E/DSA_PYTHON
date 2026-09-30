"""
Problem: Min Stack (LeetCode #155)
Difficulty: Medium
Topic: 03_stacks_queues
Subpackage: 03_stacks_queues/code/stack_state_tracking/

Problem Statement:
Design a stack that supports push, pop, top, and retrieving the minimum element
in constant time O(1).

Implement the MinStack class:
• MinStack() initializes the stack object.
• void push(int val) pushes the element val onto the stack.
• void pop() removes the element on the top of the stack.
• int top() gets the top element of the stack.
• int getMin() retrieves the minimum element in the stack.

You must implement a solution with O(1) time complexity for each function.

Constraints:
• -2^31 <= val <= 2^31 - 1
• Methods pop, top, and getMin will always be called on non-empty stacks.
• At most 3 * 10^4 calls will be made to push, pop, top, and getMin.
• Time Complexity Target: O(1) for all four methods (push, pop, top, getMin).
• Space Complexity Target: O(N) auxiliary space for running minimum tracking.
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# ==============================================================================
# 🛑 SECTION 1: LEETCODE ENVIRONMENT (DO NOT MODIFY / BUILT-IN)
# ==============================================================================
# LeetCode 155 evaluates a class implementation directly.
# No external data structures or node pointers required.


# ==============================================================================
# 🛑 SECTION 2: LOCAL TEST HARNESS & DIAGNOSTIC VISUALIZERS
# ==============================================================================
def inspect_min_stack_trace(operations: list[tuple]) -> None:
    """
    Diagnostic visualizer: Steps through MinStack operations to trace value
    storage against historical minimum state snapshots.
    """
    table = Table(title="MinStack Operation Trace", show_lines=True)
    table.add_column("Step", justify="center", style="cyan", width=6)
    table.add_column("Operation", justify="center", style="bold yellow", width=18)
    table.add_column("Stack Values", justify="center", style="white", width=22)
    table.add_column("Current Minimum", justify="center", style="green", width=16)

    # Reference simulator for visualization tracing
    sim_stack = []  # stores (val, min_so_far)
    for idx, op in enumerate(operations):
        op_name = op[0]
        if op_name == "push":
            val = op[1]
            cur_min = val if not sim_stack else min(val, sim_stack[-1][1])
            sim_stack.append((val, cur_min))
            op_desc = f"push({val})"
        elif op_name == "pop":
            popped = sim_stack.pop() if sim_stack else None
            op_desc = f"pop() -> ({popped[0]})"
        elif op_name == "top":
            top_val = sim_stack[-1][0] if sim_stack else None
            op_desc = f"top() -> {top_val}"
        elif op_name == "getMin":
            min_val = sim_stack[-1][1] if sim_stack else None
            op_desc = f"getMin() -> {min_val}"

        values_repr = str([item[0] for item in sim_stack])
        cur_min_repr = str(sim_stack[-1][1]) if sim_stack else "EMPTY"
        table.add_row(str(idx + 1), op_desc, values_repr, cur_min_repr)

    console.print(table)


# ==============================================================================
# 🎯 SECTION 3: YOUR WORKSPACE (WRITE YOUR SOLUTION HERE)
# ==============================================================================
class MinStack:
    """
    A LIFO stack supporting O(1) minimum value retrieval.

    Architectural Approaches:
    Approach A (Tuple Stack):
        - A single list storing tuples: (val, current_min).
        - When pushing 'val':
            current_min = min(val, self.stack[-1][1]) if self.stack else val
            self.stack.append((val, current_min))
        - pop() discards the top tuple, automatically restoring the previous minimum!
        - getMin() returns self.stack[-1][1].
    Approach B (Twin Stacks):
        - self.stack: stores the actual values.
        - self.min_stack: stores the running minimums.
    """

    # 👇 YOUR CODE GOES HERE 👇

    def __init__(self):
        self.main_stack: list[int] = []
        self.min_auxiliary_stack: list[int] = []

    def push(self, val: int) -> None:
        ##case both are empty !!
        if not len(self.main_stack):
            self.main_stack.append(val)
            self.min_auxiliary_stack.append(val)
            return

        ## both got items so !!
        ## append in the main but check does the current val is <= val op TOP of the min_auxiliary_stack

        self.main_stack.append(val)
        if val <= self.min_auxiliary_stack[-1]:
            self.min_auxiliary_stack.append(val)

    def pop(self) -> None:
        ### pop from auxiliary only if the pop val of the main stack is strictly equal ..

        _item = self.main_stack.pop()
        ## check that the popped item was min item or not !!
        if _item == self.min_auxiliary_stack[-1]:
            _min_item = self.min_auxiliary_stack.pop()

    def top(self) -> int:
        return self.main_stack[-1] if self.main_stack else -1

    def getMin(self) -> int:
        return self.min_auxiliary_stack[-1] if self.min_auxiliary_stack else -1


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    console.print(
        Panel("[bold cyan]🚀 LeetCode #155: Min Stack Test Suite[/bold cyan]")
    )

    # Test Suite 1: Canonical LeetCode Example
    # ["MinStack","push","push","push","getMin","pop","top","getMin"]
    # [[],[-2],[0],[-3],[],[],[],[]]
    # Expected: [None,None,None,None,-3,None,0,-2]
    min_stack = MinStack()
    ops_1 = [
        ("push", -2),
        ("push", 0),
        ("push", -3),
        ("getMin",),
        ("pop",),
        ("top",),
        ("getMin",),
    ]

    failed = False
    try:
        min_stack.push(-2)
        min_stack.push(0)
        min_stack.push(-3)
        assert (
            min_stack.getMin() == -3
        ), f"Expected getMin() == -3, got {min_stack.getMin()}"
        min_stack.pop()
        assert min_stack.top() == 0, f"Expected top() == 0, got {min_stack.top()}"
        assert (
            min_stack.getMin() == -2
        ), f"Expected getMin() == -2, got {min_stack.getMin()}"
        console.print(
            "[green]✓ Test 01 Passed:[/green] Canonical sequence (push -2, 0, -3 -> getMin -3 -> pop -> getMin -2)"
        )
    except Exception as e:
        failed = True
        console.print(f"[red]✗ Test 01 Failed:[/red] {e}")
        inspect_min_stack_trace(ops_1)

    # Test Suite 2: Monotonically Decreasing Sequence
    min_stack2 = MinStack()
    try:
        min_stack2.push(5)
        assert min_stack2.getMin() == 5
        min_stack2.push(4)
        assert min_stack2.getMin() == 4
        min_stack2.push(3)
        assert min_stack2.getMin() == 3
        min_stack2.pop()
        assert min_stack2.getMin() == 4
        min_stack2.pop()
        assert min_stack2.getMin() == 5
        console.print(
            "[green]✓ Test 02 Passed:[/green] Monotonically decreasing sequence with ascending restoration"
        )
    except Exception as e:
        if not failed:
            console.print(f"[red]✗ Test 02 Failed:[/red] {e}")

    # Test Suite 3: Duplicate Minimums Trap
    # Pushing identical minimum values [2, 1, 1, 1], then popping
    min_stack3 = MinStack()
    try:
        min_stack3.push(2)
        min_stack3.push(1)
        min_stack3.push(1)
        assert min_stack3.getMin() == 1
        min_stack3.pop()
        assert (
            min_stack3.getMin() == 1
        ), "Duplicate minimum incorrectly removed on first pop!"
        min_stack3.pop()
        assert (
            min_stack3.getMin() == 2
        ), "Failed to restore previous minimum after popping all duplicate minimums"
        console.print(
            "[green]✓ Test 03 Passed:[/green] Duplicate minimum values handled correctly without premature loss"
        )
    except Exception as e:
        if not failed:
            console.print(f"[red]✗ Test 03 Failed:[/red] {e}")

    # Test Suite 4: Negative Values & Extremes
    min_stack4 = MinStack()
    try:
        min_stack4.push(2147483647)
        min_stack4.push(-2147483648)
        assert min_stack4.getMin() == -2147483648
        assert min_stack4.top() == -2147483648
        min_stack4.pop()
        assert min_stack4.getMin() == 2147483647
        console.print(
            "[green]✓ Test 04 Passed:[/green] 32-bit extreme integer boundaries"
        )
    except Exception as e:
        if not failed:
            console.print(f"[red]✗ Test 04 Failed:[/red] {e}")
