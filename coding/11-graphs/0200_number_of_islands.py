"""
LC 200 · Number of Islands · Medium
https://leetcode.com/problems/number-of-islands/

Pattern:    grid flood fill (DFS/BFS), counting connected components
Complexity: O(R·C) time. Space is O(R·C) in the worst case for the stack.
"""

def numIslands(grid):
    R, C = len(grid), len(grid[0])
    def sink(r, c):
        stack = [(r, c)]
        grid[r][c] = '0'
        while stack:
            r, c = stack.pop()
            for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
                if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == '1':
                    grid[nr][nc] = '0'
                    stack.append((nr, nc))
    count = 0
    for r in range(R):
        for c in range(C):
            if grid[r][c] == '1':
                count += 1
                sink(r, c)
    return count


def test_number_of_islands():
    assert numIslands([list("11000"), list("11000"), list("00100"), list("00011")]) == 3
