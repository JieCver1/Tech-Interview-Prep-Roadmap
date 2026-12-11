"""
LC 0048 - Rotate Image - Medium
https://leetcode.com/problems/rotate-image/
Pattern:    Matrix & Design
Complexity: O(n^2) time, O(1) space (optimal) | O(n^2) time, O(n^2) space (original)
Problem: Rotate an n x n 2D matrix 90 degrees clockwise in-place.
Hints:
1. A 90-degree clockwise rotation swaps row and column roles and reverses horizontal order.
2. Transposing across the main diagonal then reversing each row modifies the matrix in-place with no extra grid.
Key logic:
* Optimal (transpose + reverse rows): Swap matrix[i][j] with matrix[j][i] for j > i, then reverse each row in-place.
* Original version (auxiliary grid): Copy matrix[row][col] into storage[col][n - row - 1], then copy back into matrix.
Pitfalls / follow-ups:
* Only swap upper-triangle pairs (j > i) during transpose so elements aren't swapped twice back to their original spot.
* Watch out for index mapping when writing your own coordinate formula: (row, col) -> (col, n - 1 - row) clockwise.

Quick mental anchor for the other directions on a square matrix:
- 90° clockwise: Transpose -> reverse each row
- 90° counter-clockwise: Reverse each row -> transpose (or transpose -> reverse each column)
- 180°: Reverse each row -> reverse the list of rows (same as rotating 90° clockwise twice)
"""

from typing import List


class Solution:
    # 1. Optimal (transpose + reverse rows): O(n^2) time, O(1) space
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        if n <= 1:
            return

        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for row in matrix:
            row.reverse()

    # 2. Original version (auxiliary buffer): O(n^2) time, O(n^2) space
    def rotate_original(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        if n <= 1:
            return

        storage = [[0] * n for _ in range(n)]
        for row in range(n):
            for col in range(n):
                storage[col][n - row - 1] = matrix[row][col]

        for row in range(n):
            for col in range(n):
                matrix[row][col] = storage[row][col]


def test_rotate():
    sol = Solution()
    sample = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    expected = [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

    for fn in (sol.rotate, sol.rotate_original):
        grid = [r[:] for r in sample]
        fn(grid)
        assert grid == expected