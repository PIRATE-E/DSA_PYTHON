"""
Problem: LRU Cache (LeetCode #146)
Difficulty: Medium / Hard (Classic SDE Boss Problem)
Subpackage: 02_linked_lists/code/doubly_linked_list/

Problem Statement:
Design a data structure that follows the constraints of a Least Recently Used (LRU) cache.

Implement the LRUCache class:
• LRUCache(int capacity): Initialize the LRU cache with positive size capacity.
• int get(int key): Return the value of the key if the key exists, otherwise return -1.
• void put(int key, int value): Update the value of the key if the key exists. Otherwise,
  add the key-value pair to the cache. If the number of keys exceeds the capacity from
  this operation, evict the least recently used key.

The functions get and put must each run in O(1) average time complexity.

Constraints:
• 1 <= capacity <= 3000
• 0 <= key <= 10^4
• 0 <= value <= 10^5
• At most 2 * 10^5 calls will be made to get and put.
• Strict O(1) Average Time Complexity for both get() and put().
• Auxiliary Space Target: O(capacity) nodes stored in memory.

Benchmark Test Cases:
Refer to Section 4 for complete trace execution.
"""

from operator import ne
from typing import Optional
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

cs = Console()


# ==============================================================================
# 🛑 SECTION 1: DOUBLY LINKED LIST NODE DEFINITION (DO NOT MODIFY)
# ==============================================================================
class Node:
    """
    Doubly Linked List Node for LRU Cache.

    CRITICAL SDE INVARIANT:
    The node MUST store BOTH key and val!
    Why? When evicting the least recently used node (tail.prev), we must remove it
    from the dictionary (del self.cache[node.key]). If key is not stored in the node,
    we cannot find which dictionary entry to delete without an O(N) reverse search!
    """

    def __init__(self, key: int = 0, val: int = 0):
        self.key = key
        self.val = val
        self.prev: Optional["Node"] = None
        self.next: Optional["Node"] = None

    def __repr__(self) -> str:
        return f"Node(k={self.key}, v={self.val})"


# ==============================================================================
# 🛑 SECTION 2: LOCAL TEST HARNESS HELPERS (DO NOT MODIFY / OFFLINE RUNNER ONLY)
# ==============================================================================
def dll_to_list(head: Node, tail: Node) -> list[tuple[int, int]]:
    """Walks forward from head (MRU) to tail (LRU) extracting (key, val) pairs."""
    result = []
    curr = head.next
    while curr and curr is not tail:
        result.append((curr.key, curr.val))
        curr = curr.next
    return result


def validate_lru_invariants(cache_obj: "LRUCache") -> tuple[bool, str]:
    """
    Validates the 3 mandatory structural contracts of an LRU Cache:
    1. Size Sync: len(self.cache) must equal total data nodes between head and tail.
    2. Symmetry: Every node.next.prev must be node, and node.prev.next must be node.
    3. Map-Node Alignment: For every (k, node) in self.cache, node.key must == k.
    """
    # Contract 1 & 2: Walk list
    curr = cache_obj.head
    visited = set()
    node_count = 0

    while curr:
        if id(curr) in visited:
            return False, f"Cycle detected in Doubly Linked List at {curr}!"
        visited.add(id(curr))

        if curr.next:
            if curr.next.prev is not curr:
                return (
                    False,
                    f"Broken link: {curr}.next.prev does NOT point back to {curr}!",
                )
        curr = curr.next

    # Count real data nodes
    curr = cache_obj.head.next
    while curr and curr is not cache_obj.tail:
        node_count += 1
        # Contract 3: Check dictionary alignment
        if curr.key not in cache_obj.cache:
            return (
                False,
                f"Node with key {curr.key} exists in DLL but missing in hash map!",
            )
        if cache_obj.cache[curr.key] is not curr:
            return (
                False,
                f"Hash map pointer for key {curr.key} does not match DLL node reference!",
            )
        curr = curr.next

    if node_count != len(cache_obj.cache):
        return (
            False,
            f"Desynchronization: DLL has {node_count} nodes, but hash map has {len(cache_obj.cache)} entries!",
        )

    return True, "All LRU structural invariants verified (sync, symmetry, alignment)."


# ==============================================================================
# 🎯 SECTION 3: YOUR WORKSPACE (WRITE YOUR SOLUTION HERE)
# ==============================================================================
class LRUCache:
    """
    Least Recently Used (LRU) Cache implementation using Hash Map + Doubly Linked List.

    Architecture:
    1. self.cache: dict[int, Node] -> Maps key to Node reference for O(1) lookup.
    2. self.head: Dummy MRU Sentinel (Left Boundary).
    3. self.tail: Dummy LRU Sentinel (Right Boundary).
       Initial setup: head.next = tail, tail.prev = head.
    4. Two atomic pointer helpers:
       - _remove(node): Extracts node from its current spot in O(1).
       - _insert_at_head(node): Inserts node right after self.head in O(1).
    """

    def __init__(self, capacity: int):
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇
        self.capacity: int = capacity

        self.head: Node = Node(-1, -1)
        self.tail: Node = Node(-10, -10)

        self.head.next = self.tail
        self.tail.prev = self.head

        self.cache: dict[int, Node] = {}

    def _remove(self, node: Node) -> None:
        """Helper: Unhooks an existing node from the DLL in O(1)."""
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇
        key = node.key
        prev = node.prev
        next = node.next

        # btw sentinels are always there so !!
        if not prev or not prev.next:
            raise
        if not next or not next.prev:
            raise

        prev.next = next
        next.prev = prev

    def _insert_at_head(self, node: Node) -> None:
        """Helper: Inserts an existing node right after self.head (MRU position) in O(1)."""
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇

        curr_head = self.head.next
        if not curr_head:  # sentinel tail is there
            raise
        self.head.next = node
        curr_head.prev = node
        node.prev = self.head
        node.next = curr_head

    def get(self, key: int) -> int:
        """
        Returns value if key exists; else -1.
        If key exists, access promotes node to MRU (head).
        """
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇
        if not (target_node := self.cache.get(key)):
            return -1
        ## unlink the target node then put on head !!
        self._remove(target_node)
        self._insert_at_head(target_node)
        return target_node.val

    def put(self, key: int, value: int) -> None:
        """
        Inserts or updates (key, value).
        If key exists: update value and promote to MRU.
        If key is new:
            if at capacity: evict LRU node (tail.prev) from both DLL and hash map!
            allocate new node, insert at head, store in map.
        """
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇
        ## go with worst condition key is not there and cache is full!!
        if not (target_node := self.cache.get(key)):
            if len(self.cache) >= self.capacity:
                if not self.tail.prev:
                    raise
                delete_node = self.tail.prev
                self._remove(delete_node)
                _ = self.cache.pop(delete_node.key)

                new_node = Node(key, value)
                self._insert_at_head(new_node)
                self.cache[key] = new_node
            else:
                ## key is not there cache is not full!!
                new_node = Node(key, value)
                self._insert_at_head(new_node)
                self.cache[key] = new_node
        ## key is there !!
        else:
            target_node.val = value
            self._remove(target_node)
            self._insert_at_head(target_node)


# ==============================================================================
# 🧪 SECTION 4: BENCHMARK TEST SUITE (OFFLINE RUNNER)
# ==============================================================================
def run_benchmark_tests():
    cs.print(
        Panel.fit(
            "[bold cyan]LeetCode #146: LRU Cache[/bold cyan]\n"
            "[dim]Verifying O(1) Get/Put, Eviction Policy, and Map-DLL Synchronization[/dim]",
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
    # put(1, 1), put(2, 2), get(1) -> 1
    # put(3, 3) -> evicts key 2!
    # get(2) -> -1
    # put(4, 4) -> evicts key 1!
    # get(1) -> -1, get(3) -> 3, get(4) -> 4
    # -------------------------------------------------------------------------
    try:
        lru = LRUCache(2)
        lru.put(1, 1)
        lru.put(2, 2)
        r1 = lru.get(1)  # returns 1, promotes 1 to MRU (order: 1 -> 2)
        lru.put(3, 3)  # evicts 2 (order: 3 -> 1)
        r2 = lru.get(2)  # returns -1
        lru.put(4, 4)  # evicts 1 (order: 4 -> 3)
        r3 = lru.get(1)  # returns -1
        r4 = lru.get(3)  # returns 3 (order: 3 -> 4)
        r5 = lru.get(4)  # returns 4 (order: 4 -> 3)

        ok_inv, msg = validate_lru_invariants(lru)
        p1 = r1 == 1 and r2 == -1 and r3 == -1 and r4 == 3 and r5 == 4 and ok_inv
    except Exception as e:
        p1 = False
        msg = str(e)

    all_passed = all_passed and p1
    table.add_row(
        "Test 1",
        "Standard LeetCode Example 1",
        "put(1,1), put(2,2), get(1)->1, put(3,3), get(2)->-1, put(4,4), get(1)->-1, get(3)->3, get(4)->4",
        "[green]CORRECT[/green]" if p1 else f"[red]FAIL: {msg}[/red]",
        "[bold green]PASSED[/bold green]" if p1 else "[bold red]FAILED[/bold red]",
    )

    # -------------------------------------------------------------------------
    # Test 2: Overwrite Existing Key Updates Value and Promotes to MRU
    # Capacity: 2
    # put(2, 1), put(2, 2), get(2) -> 2
    # put(1, 1), put(4, 1) -> should evict 1, NOT 2!
    # get(2) -> 2
    # -------------------------------------------------------------------------
    try:
        lru2 = LRUCache(2)
        lru2.put(2, 1)
        lru2.put(2, 2)
        r2_1 = lru2.get(2)  # returns 2
        lru2.put(1, 1)  # order: 1 -> 2
        lru2.put(
            4, 1
        )  # evicts 2? Wait: 1 was put after 2, so order before 4 was: 1 -> 2. Evicts 2!
        r2_2 = lru2.get(2)  # returns -1
        ok_inv2, msg2 = validate_lru_invariants(lru2)
        p2 = r2_1 == 2 and r2_2 == -1 and ok_inv2
    except Exception as e:
        p2 = False
        msg2 = str(e)

    all_passed = all_passed and p2
    table.add_row(
        "Test 2",
        "Key Overwrite & Promotion",
        "put(2,1), put(2,2), get(2)->2, put(1,1), put(4,1)->evicts 2, get(2)->-1",
        "[green]CORRECT[/green]" if p2 else f"[red]FAIL: {msg2}[/red]",
        "[bold green]PASSED[/bold green]" if p2 else "[bold red]FAILED[/bold red]",
    )

    # -------------------------------------------------------------------------
    # Test 3: Single Capacity Cache (Edge Case)
    # Capacity: 1
    # put(2, 1), get(2) -> 1, put(3, 2), get(2) -> -1, get(3) -> 2
    # -------------------------------------------------------------------------
    try:
        lru3 = LRUCache(1)
        lru3.put(2, 1)
        r3_1 = lru3.get(2)
        lru3.put(3, 2)
        r3_2 = lru3.get(2)
        r3_3 = lru3.get(3)
        ok_inv3, msg3 = validate_lru_invariants(lru3)
        p3 = r3_1 == 1 and r3_2 == -1 and r3_3 == 2 and ok_inv3
    except Exception as e:
        p3 = False
        msg3 = str(e)

    all_passed = all_passed and p3
    table.add_row(
        "Test 3",
        "Single Element Capacity (Cap=1)",
        "put(2,1), get(2)->1, put(3,2)->evicts 2, get(2)->-1, get(3)->2",
        "[green]CORRECT[/green]" if p3 else f"[red]FAIL: {msg3}[/red]",
        "[bold green]PASSED[/bold green]" if p3 else "[bold red]FAILED[/bold red]",
    )

    # -------------------------------------------------------------------------
    # Test 4: Access Non-Existent Key Does Not Mutate State
    # Capacity: 2
    # get(5) -> -1, put(1, 10), get(5) -> -1
    # -------------------------------------------------------------------------
    try:
        lru4 = LRUCache(2)
        r4_1 = lru4.get(5)
        lru4.put(1, 10)
        r4_2 = lru4.get(5)
        ok_inv4, msg4 = validate_lru_invariants(lru4)
        p4 = r4_1 == -1 and r4_2 == -1 and ok_inv4
    except Exception as e:
        p4 = False
        msg4 = str(e)

    all_passed = all_passed and p4
    table.add_row(
        "Test 4",
        "Non-Existent Key Handling",
        "get(5)->-1 on empty, put(1,10), get(5)->-1",
        "[green]CORRECT[/green]" if p4 else f"[red]FAIL: {msg4}[/red]",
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
        )


if __name__ == "__main__":
    run_benchmark_tests()
