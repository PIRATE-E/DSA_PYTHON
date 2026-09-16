"""
Problem: Design Browser History (LeetCode #1472)
Difficulty: Medium
Subpackage: 02_linked_lists/code/doubly_linked_list/

Problem Statement:
You have a browser of one tab where you start on the homepage and you can visit another url,
get back in the history number of steps or move forward in the history number of steps.

Implement the BrowserHistory class:
• BrowserHistory(string homepage): Initializes the object with the homepage of the browser.
• void visit(string url): Visits url from the current page. It clears up all the forward history.
• string back(int steps): Move steps back in history. If you can only return x steps in the history
  and steps > x, you will return only x steps. Return the current url after moving back in history at most steps.
• string forward(int steps): Move steps forward in history. If you can only forward x steps in the history
  and steps > x, you will forward only x steps. Return the current url after moving forward in history at most steps.

Constraints:
• 1 <= homepage.length <= 20
• 1 <= url.length <= 20
• 1 <= steps <= 100
• homepage and url consist of '.' or lower case English letters.
• At most 5000 calls will be made to visit, back, and forward.
• Time Complexity Target:
    - visit: O(1)
    - back: O(steps)
    - forward: O(steps)
• Auxiliary Space Target: O(N) total nodes across history.

Benchmark Test Cases:
Refer to Section 4 for complete trace execution.
"""

from typing import Optional


# ==============================================================================
# 🛑 SECTION 1: DOUBLY LINKED LIST NODE DEFINITION (DO NOT MODIFY)
# ==============================================================================
class Node:
    def __init__(self, url: str):
        self.url = url
        self.prev: Optional["Node"] = None
        self.next: Optional["Node"] = None

    def __repr__(self) -> str:
        return f"Node('{self.url}')"


# ==============================================================================
# 🛑 SECTION 2: LOCAL TEST HARNESS HELPERS (DO NOT MODIFY / OFFLINE RUNNER ONLY)
# ==============================================================================
def history_to_list(start_node: Node) -> list[str]:
    """Helper: Walks from earliest homepage to end of active history."""
    curr = start_node
    while curr.prev:
        curr = curr.prev
    result = []
    while curr:
        result.append(curr.url)
        curr = curr.next
    return result


# ==============================================================================
# 🎯 SECTION 3: YOUR WORKSPACE (WRITE YOUR SOLUTION HERE)
# ==============================================================================
class BrowserHistory:
    """
    Browser history navigation using a Doubly Linked List.

    Key Invariants:
    1. self.curr tracks the active web page.
    2. visit(url):
       - Allocate Node(url).
       - self.curr.next = new_node
       - new_node.prev = self.curr
       - self.curr = new_node
       - Note: Setting self.curr.next = new_node automatically severs/clears old forward history!
    3. back(steps):
       - Step backwards while steps > 0 and self.curr.prev is not None.
       - Return self.curr.url.
    4. forward(steps):
       - Step forward while steps > 0 and self.curr.next is not None.
       - Return self.curr.url.
    """

    def __init__(self, homepage: str):
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇
        self.head = Node("sentinal_head")

        self.tail = Node("sentinal_tail")
        ## head -> tail
        self.head.prev = None
        self.head.next = self.tail
        ## head <- tail
        self.tail.prev = self.head
        self.tail.next = None

        ## inserting the homepage !!

        home_page_node = Node(homepage)
        ## head -> homepage <- tail
        self.head.next = home_page_node
        self.tail.prev = home_page_node
        ## <--homepage-->
        home_page_node.prev = self.head
        home_page_node.next = self.tail

        ## curr set up
        self.curr: Node = home_page_node

    def visit(self, url: str) -> None:
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇
        new_page_node = Node(url)
        ## append
        self.curr.next = new_page_node
        new_page_node.prev = self.curr
        ## update curr
        self.curr = new_page_node

    def back(self, steps: int) -> str:
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇
        while steps > 0 and self.curr.prev and self.curr.prev.url != "sentinal_head":
            # and self.curr.prev.url == "sentinal_head":
            self.curr = self.curr.prev
            steps -= 1
        return self.curr.url

    def forward(self, steps: int) -> str:
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇

        while steps > 0 and self.curr.next and self.curr.next.url != "sentinal_tail":
            self.curr = self.curr.next
            steps -= 1
        return self.curr.url


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    # Test 1: Official LeetCode Example 1
    bh = BrowserHistory("leetcode.com")
    bh.visit("google.com")
    bh.visit("facebook.com")
    bh.visit("youtube.com")

    print("history:-", history_to_list(bh.head))
    print("current node :-", bh.curr)

    r1 = bh.back(1)
    print(
        f"Test 1.1 | back(1)    | Got: {r1} | Expected: facebook.com | {'PASS' if r1 == 'facebook.com' else 'FAIL'}"
    )

    r2 = bh.back(1)
    print(
        f"Test 1.2 | back(1)    | Got: {r2} | Expected: google.com   | {'PASS' if r2 == 'google.com' else 'FAIL'}"
    )

    r3 = bh.forward(1)
    print(
        f"Test 1.3 | forward(1) | Got: {r3} | Expected: facebook.com | {'PASS' if r3 == 'facebook.com' else 'FAIL'}"
    )

    bh.visit("linkedin.com")  # Should clear forward history (youtube.com)

    r4 = bh.forward(2)
    print(
        f"Test 1.4 | forward(2) | Got: {r4} | Expected: linkedin.com | {'PASS' if r4 == 'linkedin.com' else 'FAIL'}"
    )

    r5 = bh.back(2)
    print(
        f"Test 1.5 | back(2)    | Got: {r5} | Expected: google.com   | {'PASS' if r5 == 'google.com' else 'FAIL'}"
    )

    r6 = bh.back(7)
    print(
        f"Test 1.6 | back(7)    | Got: {r6} | Expected: leetcode.com | {'PASS' if r6 == 'leetcode.com' else 'FAIL'}"
    )

    # Test 2: Boundary test — stepping past homepage
    bh2 = BrowserHistory("home.org")
    r_boundary_back = bh2.back(5)
    print(
        f"Test 2   | back past homepage | Got: {r_boundary_back} | Expected: home.org | {'PASS' if r_boundary_back == 'home.org' else 'FAIL'}"
    )

    # Test 3: Boundary test — stepping past latest page
    r_boundary_fwd = bh2.forward(5)
    print(
        f"Test 3   | forward past end   | Got: {r_boundary_fwd} | Expected: home.org | {'PASS' if r_boundary_fwd == 'home.org' else 'FAIL'}"
    )
