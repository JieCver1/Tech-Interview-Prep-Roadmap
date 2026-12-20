# 15 · Backtracking

**When to use:** generating all subsets, permutations, combinations, or searching paths in a grid/decision tree with pruning

**Picture:** Walking down a branching maze—drop a breadcrumb (`path.append`), explore, then pick the breadcrumb back up (`path.pop`) before trying the next branch.

**Template:**
```python
res = []
def backtrack(start, path):
    res.append(path[:])
    for i in range(start, len(nums)):
        path.append(nums[i])
        backtrack(i + 1, path)
        path.pop()
backtrack(0, [])
```

**Typical Complexity:** `O(2^n)` for subsets/combinations, `O(n!)` for permutations

[All patterns](../README.md) · [Open notebook](15-backtracking.ipynb)

**Problems:**
- [ ] LC 78 · Subsets *(Medium)*
- [ ] LC 46 · Permutations *(Medium)*
- [ ] LC 39 · Combination Sum *(Medium)*
- [ ] LC 79 · Word Search *(Medium)*

**Common mistakes:**
- Appending `path` instead of a copy `path[:]` (every entry in `res` ends up pointing to the same empty list)
- Forgetting to undo state (`path.pop()` or restoring visited grid cell) after the recursive call
- Reusing elements when you shouldn't (`i + 1` vs `i`) or missing duplicate-skipping (`if i > start and nums[i] == nums[i - 1]: continue`)
