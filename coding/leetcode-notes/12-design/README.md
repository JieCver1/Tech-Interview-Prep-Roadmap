# 12 · Matrix & Design
**When to use:**  in-place matrix/grid transformations, spatial coordinate remapping, or stateful data-structure design requiring O(1) or amortized operations
**Picture:**  Re-indexing a grid or maintaining a custom structure where each operation preserves a clean structural invariant.
**Template:**
```python
n = len(matrix)
for i in range(n):
    for j in range(i + 1, n):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
for row in matrix:
    row.reverse()
```
**Typical Complexity:**  O(n²) time, O(1) space (for in-place square grid rotation)
[All patterns](../README.md) · [Open notebook](12-design.ipynb)
**Problems:**
*  [x] [LC 48 · Rotate Image](12-design.ipynb) —  *transpose (`j > i`) then reverse each row for O(1)-space 90° clockwise rotation*
*  [x] [LC 66 · Plus One](12-design.ipynb) —  *right-to-left carry scan; return `[1] + digits` only if all 9s*
*  [x] [LC 1672 · Richest Customer Wealth](12-design.ipynb) —  *row-wise `sum()` + `max()` (`max(sum(c) for c in accounts)`)*
*  [ ] LC 54 · Spiral Matrix  *(practice, no solution yet)*
*  [ ] LC 73 · Set Matrix Zeroes  *(practice, no solution yet)*
*  [ ] LC 146 · LRU Cache  *(practice, no solution yet)*
**Common mistakes:**
*  Swapping all `(i, j)` pairs instead of only `j > i` during transpose, which swaps elements twice back to their original spot
*  Assuming a square `n × n` matrix when given a rectangular `m × n` grid that changes shape on transpose
*  Mutating grid cells in-place while still reading rows/columns that have already been overwritten

--------------------------------------------------------------------------------

#### LC 48 · Rotate Image (Medium)
**Pattern:**  matrix manipulation (transpose + reverse rows)
**Key logic:**  rotating an n × n matrix 90° clockwise moves `(row, col)` to `(col, n - 1 - row)`. Instead of allocating a second grid, transpose across the main diagonal (`j > i`) to turn rows into columns, then reverse each row in place.
**Complexity:**
*  Transpose + reverse rows: O(n²) time, O(1) space.
*  Auxiliary grid (`storage[col][n - row - 1]`): O(n²) time, O(n²) space.
**Pitfalls / follow-ups:**
*  Swap only upper-triangle pairs (`for j in range(i + 1, n)`) during transpose so entries aren't swapped twice back to where they started.
*  Assumes a square n × n matrix; rectangular m × n matrices change shape on transpose and can't be rotated in place the same way.
*  90° counter-clockwise is reverse each row then transpose (or transpose then reverse each column).

--------------------------------------------------------------------------------

**Code + tests:**  [`12-design.ipynb`](12-design.ipynb)