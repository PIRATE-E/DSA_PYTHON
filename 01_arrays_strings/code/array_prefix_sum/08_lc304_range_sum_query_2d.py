"""
Problem: LeetCode #304 — Range Sum Query 2D - Immutable (2D Matrix Prefix Sum & Inclusion-Exclusion)
Difficulty: Medium
Subpackage: 01_arrays_strings/code/array_prefix_sum/

Problem Statement:
Given a 2D matrix matrix, handle multiple queries of the following type:
• Calculate the sum of the elements of matrix inside the rectangle defined by its upper left corner (row1, col1)
  and lower right corner (row2, col2).

Implement the NumMatrix class:
• NumMatrix(int[][] matrix) Initializes the object with the integer matrix matrix.
• int sumRegion(int row1, int col1, int row2, int col2) Returns the sum of the elements of matrix inside the
  rectangle defined by its upper left corner (row1, col1) and lower right corner (row2, col2).

You must design an algorithm where sumRegion works in O(1) time complexity.

Constraints:
• m == len(matrix)
• n == len(matrix[i])
• 1 <= m, n <= 200
• -10^4 <= matrix[i][j] <= 10^4
• 0 <= row1 <= row2 < m
• 0 <= col1 <= col2 < n
• At most 10^4 calls will be made to sumRegion.

Complexity Targets:
• Constructor Time Complexity: O(R * C) to build the 2D prefix table.
• Query Time Complexity: O(1) constant time per sumRegion call.
• Space Complexity: O(R * C) auxiliary space for the (R+1) x (C+1) prefix grid.

Benchmark Test Cases:
Matrix:
[
  [3, 0, 1, 4, 2],
  [5, 6, 3, 2, 1],
  [1, 2, 0, 1, 5],
  [4, 1, 0, 1, 7],
  [1, 0, 3, 0, 5]
]
• Query 1: sumRegion(2, 1, 4, 3) -> Expected Output: 8
• Query 2: sumRegion(1, 1, 2, 2) -> Expected Output: 11
• Query 3: sumRegion(1, 2, 2, 4) -> Expected Output: 12
• Query 4: sumRegion(0, 0, 0, 0) -> Expected Output: 3  (Single top-left cell)
• Query 5: sumRegion(0, 0, 4, 4) -> Expected Output: 58 (Full matrix sum)
"""

from temppp2d import col, show_matrix


class NumMatrix:
    def __init__(self, matrix: list[list[int]]):
        self.m: list[list[int]] = matrix
        self.mrow: int = len(matrix)
        self.mcol: int = len(matrix[0])

        ## padding with the 0 on both starting of row and column also intialize other rows and cols with 0 as placeholer
        self.p = [[0 for _ in range(0, self.mcol + 1)] for _ in range(0, self.mrow + 1)]
        # show_matrix(self.p, "0 transformed ")

        # Calculate self.prefix of the whole matrix
        for r in range(1, self.mrow + 1):
            for c in range(1, self.mcol + 1):
                self.p[r][c] = (
                    self.p[r - 1][c]  # left
                    + self.p[r][c - 1]  # above
                    - self.p[r - 1][
                        c - 1  # above and left prefix sum which got added twice !!
                    ]
                    + matrix[r - 1][
                        c - 1
                    ]  # original current place element do not confuse this is the original place of current prefix but because it is padded so !!
                )

        # find the rectagle's or cordinate's sum

        show_matrix(self.p, "self.prefix matrix")

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        # return (
        #     self.p[row2][col2] - self.p[row2 - 1][col2] - self.p[row1][col - 1] + self.p[row1 - 1][col1 - 1]
        # ) ### this is the unself.padded formulla because we added self.padding we have to (+1) on every index of row and column !!
        return (
            self.p[row2 + 1][col2 + 1]
            - self.p[row1][col2 + 1]
            - self.p[row2 + 1][col1]
            + self.p[row1][col1]
        )


if __name__ == "__main__":
    matrix = [
        [3, 0, 1, 4, 2],
        [5, 6, 3, 2, 1],
        [1, 2, 0, 1, 5],
        [4, 1, 0, 1, 7],
        [1, 0, 3, 0, 5],
    ]
    show_matrix(matrix, "main metrix")
    num_matrix = NumMatrix(matrix)

    test_queries = [
        (2, 1, 4, 3, 8),
        (1, 1, 2, 2, 11),
        (1, 2, 2, 4, 12),
        (0, 0, 0, 0, 3),
        (0, 0, 4, 4, 58),
    ]
    for r1, c1, r2, c2, expected in test_queries:
        result = num_matrix.sumRegion(r1, c1, r2, c2)
        print(
            f"sumRegion({r1}, {c1}, {r2}, {c2}) | Got: {result} | Expected: {expected}"
        )
