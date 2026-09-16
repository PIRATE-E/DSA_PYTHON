"""
Problem: LFU Cache (LeetCode #460)
Difficulty: Hard (The Crowning Grand Boss of Topic 2: Linked Lists)
Subpackage: 02_linked_lists/code/doubly_linked_list/

Problem Statement:
Design and implement a data structure for a Least Frequently Used (LFU) cache.

Implement the LFUCache class:
• LFUCache(int capacity): Initializes the object with the capacity of the data structure.
• int get(int key): Gets the value of the key if the key exists in the cache.
  Otherwise, returns -1.
• void put(int key, int value): Update the value of the key if present, or inserts the key
  if not already present. When the cache reaches its capacity, it should invalidate and
  remove the least frequently used key before inserting a new item. For this problem,
  when there is a tie (two or more keys with the same frequency), the least recently used
  key should be invalidated.

To determine the least frequently used key, a use counter is maintained for each key in
the cache. The key with the smallest use counter is the least frequently used key.

When a key is first inserted into the cache, its use counter is set to 1 (due to the put
operation). The use counter for a key in the cache is incremented either a get or put
operation is called on it.

The functions get and put must each run in O(1) average time complexity.

Constraints:
• 0 <= capacity <= 10^4  (⚠️ Note: capacity can be 0!)
• 0 <= key <= 10^5
• 0 <= value <= 10^9
• At most 2 * 10^5 calls will be made to get and put.
• Strict O(1) Average Time Complexity for both get() and put().
• Auxiliary Space Target: O(capacity) across frequency buckets.

Benchmark Test Cases:
Refer to Section 4 for complete trace execution.
"""

import traceback
from pathlib import Path
from typing import Any, Optional

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

cs = Console()


# ==============================================================================
# 🛑 SECTION 1: LFU DATA NODE (DO NOT MODIFY DATA ATTRIBUTES)
# ==============================================================================
class Node:
    """
    Bare data node storing key, val, frequency count, and bidirectional links.
    Required for test harness inspection and cache operations.
    """

    def __init__(self, key: int = 0, val: int = 0):
        self.key: int = key
        self.val: int = val
        self.freq: int = 1
        self.prev: Optional["Node"] = None
        self.next: Optional["Node"] = None

    def __repr__(self) -> str:
        nodes = []
        curr = self
        visited = set()
        while curr:
            if id(curr) in visited:
                nodes.append(f"Cycle({curr.val})")
                break
            visited.add(id(curr))
            if curr.val == -1:
                nodes.append("[HEAD]")
            elif curr.val == -10:
                nodes.append("[TAIL]")
            else:
                nodes.append(str(curr.val))
            curr = curr.next
        return " -> ".join(nodes) + (
            "" if nodes and "Cycle" in nodes[-1] else " -> None"
        )


# ==============================================================================
# 💡 ARCHITECTURAL HINT FOR SECTION 3 (COMMENT ONLY - BUILD YOURSELF):
# To achieve strict O(1) time complexity in LFU Cache, each frequency tier needs
# an ordered bucket (such as a Doubly Linked List with dummy head & dummy tail).
# The bucket must support:
#   1. insert_at_head(node): adds a node as Most Recently Used (MRU) for that frequency.
#   2. remove(node): unlinks an arbitrary node in O(1) when its frequency is promoted.
#   3. remove_tail(): evicts the Least Recently Used (LRU) node in O(1) for tie-breaking.
#
# You may implement a helper class (e.g., DoublyLinkedList) or inline pointer
# methods directly in Section 3. The choice and implementation are 100% yours!
# ==============================================================================


# ==============================================================================
# 🛑 SECTION 2: RICH DIAGNOSTICS & TEST HARNESS HELPERS (OFFLINE RUNNER ONLY)
# ==============================================================================
def inspect_cache_state(cache_obj: "LFUCache") -> dict[str, Any]:
    """Safely inspects internal cache state regardless of specific attribute naming."""
    key_map = (
        getattr(cache_obj, "key_to_node", None)
        or getattr(cache_obj, "cache", None)
        or {}
    )
    freq_map = (
        getattr(cache_obj, "freq_to_dll", None)
        or getattr(cache_obj, "freq_map", None)
        or {}
    )
    min_freq = getattr(cache_obj, "min_freq", None)
    capacity = getattr(cache_obj, "capacity", None)
    current_len = getattr(cache_obj, "current_len", None)
    return {
        "capacity": capacity,
        "size": len(key_map) if isinstance(key_map, dict) else 0,
        "min_freq": min_freq,
        "keys": list(key_map.keys()) if isinstance(key_map, dict) else [],
        "freq_map": freq_map,
        "current_len": current_len,
    }


def visualize_lfu_state(
    cache_obj: "LFUCache", title: str = "Live LFU Cache State"
) -> None:
    """Renders a Rich Panel displaying the inner actual reality of the LFU Cache."""
    state = inspect_cache_state(cache_obj)

    table = Table(show_header=True, header_style="bold magenta", expand=True)
    table.add_column("Property", style="cyan", width=22)
    table.add_column("Inner Actual Reality / Value", style="white")

    table.add_row("Capacity", str(state["capacity"]))
    table.add_row("Active Items Count", str(state["size"]))
    table.add_row("Global min_freq", str(state["min_freq"]))
    table.add_row("Active Keys in Map", str(state["keys"]))
    table.add_row("Active Keys in Map len ", str(state["current_len"]))

    # Frequency Buckets breakdown
    freq_desc = []
    freq_map = state["freq_map"]
    if isinstance(freq_map, dict):
        for freq, dll in sorted(freq_map.items()):
            nodes = []
            if hasattr(dll, "head") and hasattr(dll, "tail"):
                curr = dll.head.next
                visited = set()
                while curr and curr is not dll.tail and id(curr) not in visited:
                    visited.add(id(curr))
                    nodes.append(f"Node(k={curr.key}, v={curr.val})")
                    curr = curr.next
                chain = " ⇄ ".join(nodes) if nodes else "[Empty]"
                dll_size = getattr(dll, "size", len(dll))
                freq_desc.append(
                    f"Freq {freq} (size={dll_size}): [Dummy Head] ⇄ {chain} ⇄ [Dummy Tail]"
                )
            else:
                dll_size = getattr(
                    dll, "size", len(dll) if hasattr(dll, "__len__") else "?"
                )
                freq_desc.append(f"Freq {freq}: size={dll_size}")
    table.add_row("Frequency Buckets", "\n".join(freq_desc) if freq_desc else "[None]")

    cs.print(
        Panel(
            table, title=f"[bold yellow]🔍 {title}[/bold yellow]", border_style="yellow"
        )
    )


def render_failure_diagnostic(
    test_id: str,
    step_description: str,
    expected_output: Any,
    actual_output: Any,
    cache_obj: Optional["LFUCache"] = None,
    invariant_error: Optional[str] = None,
    exception: Optional[Exception] = None,
) -> None:
    """
    Renders a comprehensive Rich diagnostic panel contrasting:
    - Expected Output / Invariant Target (Assumed Constraint)
    - Inner Actual Reality (Observed Value & Cache State)
    - Exception Crash Location (Exact last traceback frame, line no, and function)
    """
    diag_table = Table(show_header=True, header_style="bold red", expand=True)
    diag_table.add_column("Diagnostic Field", style="bold yellow", width=22)
    diag_table.add_column("Details", style="white")

    diag_table.add_row("Failed Test", test_id)
    diag_table.add_row(
        "Failing Operation", f"[bold cyan]{step_description}[/bold cyan]"
    )
    diag_table.add_row("Expected Target", f"[bold green]{expected_output}[/bold green]")
    diag_table.add_row("Inner Actual Reality", f"[bold red]{actual_output}[/bold red]")
    if invariant_error:
        diag_table.add_row(
            "Broken Invariant", f"[bold red]{invariant_error}[/bold red]"
        )
    if exception is not None:
        tb_frames = traceback.extract_tb(exception.__traceback__)
        if tb_frames:
            last_frame = tb_frames[-1]
            filename = Path(last_frame.filename).name
            diag_table.add_row(
                "Exception Raised",
                f"[bold red]{type(exception).__name__}: {exception}[/bold red]",
            )
            diag_table.add_row(
                "Crash Location",
                f"[yellow]{filename}:{last_frame.lineno} in [bold]{last_frame.name}()[/bold][/yellow]",
            )
            diag_table.add_row(
                "Failing Code Line", f"[bold cyan]{last_frame.line}[/bold cyan]"
            )

    cs.print(
        Panel(
            diag_table,
            title=f"[bold red]❌ TEST FAILED: {test_id}[/bold red]",
            border_style="red",
        )
    )
    if cache_obj:
        visualize_lfu_state(
            cache_obj, title=f"Cache Snapshot at Failure: {step_description}"
        )


def validate_lfu_invariants(cache_obj: "LFUCache") -> tuple[bool, str]:
    """Validates that key lookup count matches total nodes across frequency buckets."""
    key_map = getattr(cache_obj, "key_to_node", None) or getattr(
        cache_obj, "cache", None
    )
    freq_map = getattr(cache_obj, "freq_to_dll", None) or getattr(
        cache_obj, "freq_map", None
    )

    if key_map is None or freq_map is None:
        return True, "Dynamic attributes not yet initialized."

    total_nodes_in_dlls = 0
    for dll in freq_map.values():
        if hasattr(dll, "size"):
            total_nodes_in_dlls += dll.size
        elif hasattr(dll, "__len__"):
            total_nodes_in_dlls += len(dll)

    if len(key_map) != total_nodes_in_dlls:
        return (
            False,
            f"Desync: key map has {len(key_map)} items, but frequency buckets contain {total_nodes_in_dlls} nodes!",
        )

    if len(key_map) > 0:
        min_freq = getattr(cache_obj, "min_freq", None)
        if min_freq is not None:
            min_dll = freq_map.get(min_freq)
            dll_size = getattr(
                min_dll, "size", len(min_dll) if hasattr(min_dll, "__len__") else 0
            )
            if not min_dll or dll_size == 0:
                return (
                    False,
                    f"min_freq ({min_freq}) points to an empty or non-existent frequency bucket!",
                )

    return True, "All structural invariants verified (size sync, min_freq integrity)."


# ==============================================================================
# 🎯 SECTION 3: YOUR WORKSPACE (WRITE YOUR SOLUTION HERE)
# ==============================================================================


class LinkedList:
    def __init__(self) -> None:
        self.dummy_head: Node = Node(-1, -1)
        self.dummy_tail: Node = Node(-10, -10)
        self.dummy_head.next = self.dummy_tail
        self.dummy_tail.prev = self.dummy_head
        self.current_len: int = 0  # BUG: making this 0 cause exception !!
        # if you didnt change the section of delete linked list on basis of (len) of nodes in linked list

    def __len__(self) -> int:
        return self.current_len

    # atomic functions !!
    def insert_at_head(self, head_node: Node):
        curr_head = self.dummy_head.next
        if not curr_head:  # sentinel tail is there
            raise
        self.dummy_head.next = head_node
        curr_head.prev = head_node
        head_node.prev = self.dummy_head
        head_node.next = curr_head
        self.current_len += 1

    def remove_any(self, must_exists_node: Node):
        left_n = must_exists_node.prev
        right_n = must_exists_node.next

        left_n.next = right_n
        right_n.prev = left_n

        self.current_len -= 1

    def __del__(self):
        self.dummy_head = None
        self.dummy_tail = None


class LFUCache:
    """
    Least Frequently Used (LFU) Cache implementation.

    Architecture:
    1. self.capacity: Maximum number of items allowed.
    2. self.key_to_node: dict[int, Node] -> O(1) lookup from key to Node reference.
    3. self.freq_to_dll: defaultdict(DoublyLinkedList) -> Maps frequency to its dedicated DLL.
    4. self.min_freq: int -> Tracks global minimum frequency.

    Workflows:
    • _update_freq(node):
      - Remove node from its current freq DLL.
      - If that DLL becomes empty and its freq == self.min_freq: self.min_freq += 1.
      - Increment node.freq += 1.
      - Insert node into new freq DLL at head.
    • get(key):
      - If key not present: return -1.
      - Promote node with _update_freq(node), return node.val.
    • put(key, value):
      - If capacity <= 0: return.
      - If key present: update node.val, promote with _update_freq(node).
      - If key not present:
        - If len(self.key_to_node) == capacity:
          - Evict victim = self.freq_to_dll[self.min_freq].remove_tail()
          - Delete del self.key_to_node[victim.key]
        - Allocate new Node(key, value)
        - Insert into self.freq_to_dll[1]
        - Record self.key_to_node[key] = new_node
        - Reset self.min_freq = 1
    """

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.key_to_node: dict[int, Node] = {}
        self.freq_to_dll: dict[int, LinkedList] = {}
        self.min_freq: int = 0
        self.current_len: int = 0

    def _update_freq(self, node: Node) -> None:
        """Helper: Promotes an accessed node to the next frequency bucket in O(1)."""
        # Unlink node from its current frequency tier
        linked_list: LinkedList = self.freq_to_dll[node.freq]
        linked_list.remove_any(node)

        # If bucket becomes empty, clean it up and conditionally increment min_freq
        if linked_list.current_len <= 0:
            _ = self.freq_to_dll.pop(node.freq)
            del linked_list
            if self.min_freq == node.freq:
                self.min_freq += 1

        # Promote node frequency and insert at head (MRU) of new bucket
        node.freq += 1
        may_be_linked_list = self.freq_to_dll.get(node.freq)
        if not may_be_linked_list:
            may_be_linked_list = LinkedList()
        may_be_linked_list.insert_at_head(node)
        self.freq_to_dll[node.freq] = may_be_linked_list

    def get(self, key: int) -> int:
        """Returns value if key exists; else -1. Promotes frequency."""
        if not (node_requested := self.key_to_node.get(key)):
            return -1

        # Key exists: promote frequency and return value
        self._update_freq(node_requested)
        return node_requested.val

    def put(self, key: int, value: int) -> None:
        """Inserts or updates (key, value). Evicts LFU (with LRU tie-breaker) if full."""
        if not (requested_node := self.key_to_node.get(key)):
            # Edge case: zero capacity
            if self.capacity <= 0:
                return

            # Eviction: if at capacity, evict the LRU tail from min_freq tier
            if self.current_len >= self.capacity:
                shrink_linked_list = self.freq_to_dll[self.min_freq]
                _ = self.key_to_node.pop(shrink_linked_list.dummy_tail.prev.key)
                shrink_linked_list.remove_any(shrink_linked_list.dummy_tail.prev)
                self.current_len -= 1

            # Allocate new node at frequency 1
            requested_node = Node(key, value)
            requested_node.freq = 1
            self.min_freq = 1

            min_linked_list = self.freq_to_dll.get(1)
            if not min_linked_list:
                min_linked_list = LinkedList()
            min_linked_list.insert_at_head(requested_node)
            self.freq_to_dll[1] = min_linked_list
            self.key_to_node[key] = requested_node
            self.current_len += 1
        else:
            # Key already exists: update payload and promote frequency
            requested_node.val = value
            self._update_freq(requested_node)


# ==============================================================================
# 🧪 SECTION 4: BENCHMARK TEST SUITE (OFFLINE RUNNER)
# ==============================================================================
def run_benchmark_tests():
    cs.print(
        Panel.fit(
            "[bold cyan]LeetCode #460: LFU Cache (The Crowning Grand Boss)[/bold cyan]\n"
            "[dim]Verifying Frequency Buckets, LRU Tie-Breaking, and O(1) Operations[/dim]",
            border_style="cyan",
        )
    )

    table = Table(title="Test Execution Summary", show_lines=True)
    table.add_column("Test Case", justify="center", style="bold")
    table.add_column("Description", justify="left")
    table.add_column("Operations Trace", justify="left")
    table.add_column("Result", justify="center")
    table.add_column("Status", justify="center")

    all_passed = True

    # -------------------------------------------------------------------------
    # Test 1: Standard LeetCode Example 1
    # Capacity: 2
    # put(1, 1), put(2, 2), get(1) -> 1 (freq 1=2, freq 2=1)
    # put(3, 3) -> evicts key 2 (lowest freq 1)!
    # get(2) -> -1
    # get(3) -> 3 (freq 3=2)
    # put(4, 4) -> both 1 and 3 have freq 2! Tie-break: 1 was used earlier than 3, so evict 1!
    # get(1) -> -1, get(3) -> 3, get(4) -> 4
    # -------------------------------------------------------------------------
    t1_fail_msg = ""
    p1 = True
    lfu = None
    try:
        lfu = LFUCache(2)
        lfu.put(1, 1)
        lfu.put(2, 2)

        r1 = lfu.get(1)
        if r1 != 1:
            p1 = False
            render_failure_diagnostic(
                "Test 1",
                "get(1) after put(1,1), put(2,2)",
                expected_output=1,
                actual_output=r1,
                cache_obj=lfu,
            )

        if p1:
            lfu.put(3, 3)  # evicts 2
            r2 = lfu.get(2)
            if r2 != -1:
                p1 = False
                render_failure_diagnostic(
                    "Test 1",
                    "get(2) after put(3,3) [Key 2 should be evicted]",
                    expected_output=-1,
                    actual_output=r2,
                    cache_obj=lfu,
                )

        if p1:
            r3 = lfu.get(3)
            if r3 != 3:
                p1 = False
                render_failure_diagnostic(
                    "Test 1",
                    "get(3) after put(3,3)",
                    expected_output=3,
                    actual_output=r3,
                    cache_obj=lfu,
                )

        if p1:
            lfu.put(4, 4)  # evicts 1 (LRU tie-break between 1 and 3)
            r4 = lfu.get(1)
            if r4 != -1:
                p1 = False
                render_failure_diagnostic(
                    "Test 1",
                    "get(1) after put(4,4) [Key 1 should be evicted by LRU tie-breaker]",
                    expected_output=-1,
                    actual_output=r4,
                    cache_obj=lfu,
                )

        if p1:
            r5 = lfu.get(3)
            r6 = lfu.get(4)
            if r5 != 3 or r6 != 4:
                p1 = False
                render_failure_diagnostic(
                    "Test 1",
                    "get(3) and get(4)",
                    expected_output="(3, 4)",
                    actual_output=f"({r5}, {r6})",
                    cache_obj=lfu,
                )

        if p1:
            ok_inv, inv_msg = validate_lfu_invariants(lfu)
            if not ok_inv:
                p1 = False
                render_failure_diagnostic(
                    "Test 1",
                    "Invariant Verification",
                    expected_output="Valid Invariants",
                    actual_output=inv_msg,
                    cache_obj=lfu,
                    invariant_error=inv_msg,
                )

    except Exception as e:
        p1 = False
        tb_frames = traceback.extract_tb(e.__traceback__)
        last_frame = tb_frames[-1] if tb_frames else None
        loc_str = (
            f" (line {last_frame.lineno} in {last_frame.name})" if last_frame else ""
        )
        t1_fail_msg = f"{type(e).__name__}: {e}{loc_str}"
        render_failure_diagnostic(
            "Test 1",
            "Exception raised during execution",
            expected_output="Clean Execution",
            actual_output=t1_fail_msg,
            cache_obj=lfu,
            exception=e,
        )

    all_passed = all_passed and p1
    table.add_row(
        "Test 1",
        "Standard LeetCode Example 1 (LRU Tie-Break)",
        "put(1,1), put(2,2), get(1)->1, put(3,3)->evicts 2, get(2)->-1, get(3)->3, put(4,4)->evicts 1, get(1)->-1, get(3)->3, get(4)->4",
        (
            "[green]CORRECT[/green]"
            if p1
            else f"[red]FAIL: {t1_fail_msg or 'State Mismatch'}[/red]"
        ),
        "[bold green]PASSED[/bold green]" if p1 else "[bold red]FAILED[/bold red]",
    )

    # -------------------------------------------------------------------------
    # Test 2: Zero Capacity Edge Case
    # Capacity: 0
    # put(0, 0), get(0) -> -1
    p2 = True
    t2_fail_msg = ""
    lfu2 = None
    try:
        lfu2 = LFUCache(0)
        lfu2.put(0, 0)
        r2_1 = lfu2.get(0)
        if r2_1 != -1:
            p2 = False
            render_failure_diagnostic(
                "Test 2",
                "get(0) with capacity=0",
                expected_output=-1,
                actual_output=r2_1,
                cache_obj=lfu2,
            )

        ok_inv2, msg2 = validate_lfu_invariants(lfu2)
        if not ok_inv2:
            p2 = False
            render_failure_diagnostic(
                "Test 2",
                "Invariant Verification",
                expected_output="Valid Invariants",
                actual_output=msg2,
                cache_obj=lfu2,
                invariant_error=msg2,
            )
    except Exception as e:
        p2 = False
        tb_frames = traceback.extract_tb(e.__traceback__)
        last_frame = tb_frames[-1] if tb_frames else None
        loc_str = (
            f" (line {last_frame.lineno} in {last_frame.name})" if last_frame else ""
        )
        t2_fail_msg = f"{type(e).__name__}: {e}{loc_str}"
        render_failure_diagnostic(
            "Test 2",
            "Exception raised during execution",
            expected_output="Clean Execution",
            actual_output=t2_fail_msg,
            cache_obj=lfu2,
            exception=e,
        )

    all_passed = all_passed and p2
    table.add_row(
        "Test 2",
        "Zero Capacity Edge Case (Cap=0)",
        "put(0,0) with cap=0, get(0)->-1",
        (
            "[green]CORRECT[/green]"
            if p2
            else f"[red]FAIL: {t2_fail_msg or 'State Mismatch'}[/red]"
        ),
        "[bold green]PASSED[/bold green]" if p2 else "[bold red]FAILED[/bold red]",
    )

    # -------------------------------------------------------------------------
    # Test 3: Key Overwrite Updates Value & Increments Frequency
    # Capacity: 2
    # put(1, 10), put(1, 20), get(1) -> 20 (freq becomes 3)
    # put(2, 30), put(3, 40) -> evicts 2 (freq 1), NOT 1 (freq 3)!
    # get(1) -> 20, get(2) -> -1
    p3 = True
    t3_fail_msg = ""
    lfu3 = None
    try:
        lfu3 = LFUCache(2)
        lfu3.put(1, 10)
        lfu3.put(1, 20)  # overwrite value to 20, freq becomes 2
        r3_1 = lfu3.get(1)  # returns 20, freq becomes 3
        if r3_1 != 20:
            p3 = False
            render_failure_diagnostic(
                "Test 3",
                "get(1) after overwrite put(1,20)",
                expected_output=20,
                actual_output=r3_1,
                cache_obj=lfu3,
            )

        if p3:
            lfu3.put(2, 30)  # freq 2 is 1
            lfu3.put(3, 40)  # evicts 2 (freq 1), keeping 1 (freq 3)
            r3_2 = lfu3.get(1)  # returns 20
            r3_3 = lfu3.get(2)  # returns -1
            if r3_2 != 20 or r3_3 != -1:
                p3 = False
                render_failure_diagnostic(
                    "Test 3",
                    "get(1) and get(2) after eviction",
                    expected_output="(20, -1)",
                    actual_output=f"({r3_2}, {r3_3})",
                    cache_obj=lfu3,
                )

        if p3:
            ok_inv3, msg3 = validate_lfu_invariants(lfu3)
            if not ok_inv3:
                p3 = False
                render_failure_diagnostic(
                    "Test 3",
                    "Invariant Verification",
                    expected_output="Valid Invariants",
                    actual_output=msg3,
                    cache_obj=lfu3,
                    invariant_error=msg3,
                )
    except Exception as e:
        p3 = False
        tb_frames = traceback.extract_tb(e.__traceback__)
        last_frame = tb_frames[-1] if tb_frames else None
        loc_str = (
            f" (line {last_frame.lineno} in {last_frame.name})" if last_frame else ""
        )
        t3_fail_msg = f"{type(e).__name__}: {e}{loc_str}"
        render_failure_diagnostic(
            "Test 3",
            "Exception raised during execution",
            expected_output="Clean Execution",
            actual_output=t3_fail_msg,
            cache_obj=lfu3,
            exception=e,
        )

    all_passed = all_passed and p3
    table.add_row(
        "Test 3",
        "Key Overwrite Value & Frequency Promotion",
        "put(1,10), put(1,20)->freq 2, get(1)->20, put(2,30), put(3,40)->evicts 2, get(1)->20, get(2)->-1",
        (
            "[green]CORRECT[/green]"
            if p3
            else f"[red]FAIL: {t3_fail_msg or 'State Mismatch'}[/red]"
        ),
        "[bold green]PASSED[/bold green]" if p3 else "[bold red]FAILED[/bold red]",
    )

    # -------------------------------------------------------------------------
    # Test 4: Single Capacity Cache (Cap=1)
    # -------------------------------------------------------------------------
    p4 = True
    t4_fail_msg = ""
    lfu4 = None
    try:
        lfu4 = LFUCache(1)
        lfu4.put(2, 1)
        r4_1 = lfu4.get(2)  # 1
        lfu4.put(3, 2)  # evicts 2
        r4_2 = lfu4.get(2)  # -1
        r4_3 = lfu4.get(3)  # 2
        if r4_1 != 1 or r4_2 != -1 or r4_3 != 2:
            p4 = False
            render_failure_diagnostic(
                "Test 4",
                "Cap=1 sequence",
                expected_output="(1, -1, 2)",
                actual_output=f"({r4_1}, {r4_2}, {r4_3})",
                cache_obj=lfu4,
            )

        if p4:
            ok_inv4, msg4 = validate_lfu_invariants(lfu4)
            if not ok_inv4:
                p4 = False
                render_failure_diagnostic(
                    "Test 4",
                    "Invariant Verification",
                    expected_output="Valid Invariants",
                    actual_output=msg4,
                    cache_obj=lfu4,
                    invariant_error=msg4,
                )
    except Exception as e:
        p4 = False
        tb_frames = traceback.extract_tb(e.__traceback__)
        last_frame = tb_frames[-1] if tb_frames else None
        loc_str = (
            f" (line {last_frame.lineno} in {last_frame.name})" if last_frame else ""
        )
        t4_fail_msg = f"{type(e).__name__}: {e}{loc_str}"
        render_failure_diagnostic(
            "Test 4",
            "Exception raised during execution",
            expected_output="Clean Execution",
            actual_output=t4_fail_msg,
            cache_obj=lfu4,
            exception=e,
        )

    all_passed = all_passed and p4
    table.add_row(
        "Test 4",
        "Single Element Capacity (Cap=1)",
        "put(2,1), get(2)->1, put(3,2)->evicts 2, get(2)->-1, get(3)->2",
        (
            "[green]CORRECT[/green]"
            if p4
            else f"[red]FAIL: {t4_fail_msg or 'State Mismatch'}[/red]"
        ),
        "[bold green]PASSED[/bold green]" if p4 else "[bold red]FAILED[/bold red]",
    )

    cs.print(table)
    if all_passed:
        cs.print(
            "\n[bold green]🎉 ALL 4 BENCHMARK TEST CASES PASSED SUCCESSFULLY![/bold green]\n"
        )
    else:
        cs.print(
            "\n[bold yellow]⚠️ SOME BENCHMARK TESTS FAILED OR HAVE NOT BEEN IMPLEMENTED YET.[/bold yellow]\n"
            "[dim]Review the diagnostic panels above to see Expected Target vs Inner Actual Reality.[/dim]\n"
        )


if __name__ == "__main__":
    run_benchmark_tests()
