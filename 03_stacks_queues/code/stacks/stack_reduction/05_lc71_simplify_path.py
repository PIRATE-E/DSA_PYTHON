"""
Problem: Simplify Path (LeetCode #71)
Difficulty: Medium
Topic: 03_stacks_queues
Subpackage: 03_stacks_queues/code/stack_reduction/

Problem Statement:
Given an absolute path for a Unix-style file system, which begins with a slash '/',
transform this path into its simplified canonical path.

In Unix-style file system:
• A single period '.' refers to the current directory.
• A double period '..' refers to the directory up a level (the parent directory).
• Multiple consecutive slashes '//' are treated as a single slash '/'.
• Any other format of periods such as '...' or '....' are treated as valid directory/file names.

The canonical path must adhere to the following rules:
1. The path starts with a single slash '/'.
2. Any two directories are separated by a single slash '/'.
3. The path does not end with a trailing slash '/', unless it is the root directory.
4. The path only contains the directories on the path from the root directory to the target (no '.' or '..').

Constraints:
• 1 <= path.length <= 3000
• path consists of English letters, digits, period '.', slash '/' or '_'.
• path is a valid absolute Unix path.
• Time Complexity Target: O(N) linear time.
• Space Complexity Target: O(N) auxiliary stack space.
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# ==============================================================================
# 🛑 SECTION 1: LEETCODE ENVIRONMENT (DO NOT MODIFY / BUILT-IN)
# ==============================================================================
# LeetCode 71 operates directly on strings and returns a string.
# No custom node or list classes required for this problem.


# ==============================================================================
# 🛑 SECTION 2: LOCAL TEST HARNESS & DIAGNOSTIC VISUALIZERS
# ==============================================================================
def inspect_simplify_path_trace(path: str) -> None:
    """
    Diagnostic visualizer: Breaks down Unix path tokens to illustrate
    directory pushes, parent '..' pops, and root boundary guards.
    """
    table = Table(title=f"Path Normalization Trace for: '{path}'", show_lines=True)
    table.add_column("Step", justify="center", style="cyan", width=6)
    table.add_column("Token", justify="center", style="bold yellow", width=12)
    table.add_column("Token Category", justify="center", style="magenta", width=16)
    table.add_column("Stack Action / Rule", justify="left", style="white")
    table.add_column("Stack After", justify="center", style="green", width=20)

    tokens = path.split("/")
    stack = []

    for idx, token in enumerate(tokens):
        if token == "" or token == ".":
            action = "No-op -> Ignore empty run or current dir '.'"
            cat = "NO-OP"
        elif token == "..":
            cat = "PARENT (..)"
            if stack:
                popped = stack.pop()
                action = f"Ascend to parent -> Pop '{popped}'"
            else:
                action = "At root boundary -> Cannot ascend above root!"
        else:
            cat = "DIRECTORY"
            stack.append(token)
            action = f"Descend -> Push '{token}'"

        table.add_row(str(idx + 1), f"'{token}'", cat, action, "/" + "/".join(stack))

    console.print(table)
    canonical = "/" + "/".join(stack)
    console.print(f"[bold green]Final Canonical Path:[/bold green] '{canonical}'\n")


# ==============================================================================
# 🎯 SECTION 3: YOUR WORKSPACE (WRITE YOUR SOLUTION HERE)
# ==============================================================================
class Solution:
    def simplifyPath(self, path: str) -> str:
        """
        Transforms a Unix-style absolute path into its simplified canonical form.

        Input:
            path: Absolute Unix path string starting with '/'
        Returns:
            The canonical path string.

        Architectural Workflow:
        1. Split the path on slashes: tokens = path.split("/")
           - Consecutive slashes '//' automatically produce empty strings '""'.
        2. Initialize an empty stack: dir_stack = []
        3. Iterate through each token in tokens:
           - If token in ("", "."):
               -> Do nothing (ignore empty chunks and current directory references).
           - Else if token == "..":
               -> If dir_stack is non-empty: pop the top directory!
               -> If dir_stack is empty: do nothing (root boundary protection).
           - Else:
               -> Push valid directory name onto dir_stack.
        4. Join the stack with '/' and ensure a leading slash:
           - return "/" + "/".join(dir_stack)
        """
        # 👇 YOUR CODE GOES HERE 👇

        # get the each path delimited by '/'
        only_files = path.split("/")
        special = (".", "..")
        if not only_files:
            return "/"

        valid_path_stack: list[str] = []
        for _, file in enumerate(only_files):
            ## because first ('') determines the ('/') to make start the path with ('/') other wise the path would be like 'c/b/c'
            ## even if the path is ('') insert it like this to naturally insert '/' in edge cases like c/b/c outputs !!
            ## below if state means if the file is not empty ('') and it is not special just add into the stack
            ## but we also have to add empty ('') to make it start with '/' only if there is no empty already so the path can
            ## now looks like '/c' instead of 'c' ... !!
            if not valid_path_stack:
                valid_path_stack.append("")
            # the backtrack operand !!
            if file == special[1]:
                _p = valid_path_stack.pop()
                # Cleaned for submission: print(f"popped the unncessary path=={_p}", flush=True)
            # all valid paths !! appended
            elif file and file != special[0]:
                valid_path_stack.append(file)
        # Cleaned for submission: print(f"only_files=={only_files} ****stack=={valid_path_stack}", flush=True)

        f = "/".join(valid_path_stack)
        ## what if all the path was backtrack !!
        if not f:
            return "/"
        return f


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    solver = Solution()

    test_cases = [
        # (id, input_path, expected_output, description)
        (1, "/home/", "/home", "Trailing slash removal"),
        (2, "/../", "/", "Root boundary protection (cannot pop above root)"),
        (3, "/home//foo/", "/home/foo", "Multiple consecutive slashes compressed"),
        (4, "/a/./b/../../c/", "/c", "Complex ascending and descending sequence"),
        (5, "/a/../../b/../c//.//", "/c", "Deep parent pops past root"),
        (
            6,
            "/a//b////c/d//././/..",
            "/a/b/c",
            "Multiple slash runs and trailing parent pop",
        ),
        (7, "/...", "/...", "Valid directory named '...' (3 periods treated as name)"),
        (
            8,
            "/.../a/../b/c/../d/./",
            "/.../b/d",
            "Mixed valid '...' directory and traversal",
        ),
        (9, "/", "/", "Bare root slash"),
        (
            10,
            "/_a/b_c/123/..",
            "/_a/b_c",
            "Alphanumeric and underscore directory names",
        ),
    ]

    console.print(
        Panel("[bold cyan]🚀 LeetCode #71: Simplify Path Test Suite[/bold cyan]")
    )

    passed = 0
    for test_id, path, expected, desc in test_cases:
        actual = solver.simplifyPath(path)
        is_pass = actual == expected
        if is_pass:
            passed += 1
            console.print(
                f"[green]✓ Test {test_id:02d} Passed:[/green] {desc} (Output: '{actual}')"
            )
        else:
            console.print(f"[red]✗ Test {test_id:02d} Failed:[/red] {desc}")
            console.print(f"   [yellow]Input:[/yellow] '{path}'")
            console.print(
                f"   [yellow]Expected:[/yellow] '{expected}' | [red]Actual:[/red] '{actual}'"
            )
            inspect_simplify_path_trace(path)

    console.print(f"\n[bold]{passed}/{len(test_cases)} Tests Passed[/bold]")
