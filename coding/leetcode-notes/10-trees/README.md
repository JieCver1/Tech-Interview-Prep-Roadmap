# 10 · Trees

**When to use:** hierarchical recursion (DFS post-order/pre-order), level-by-level traversal (BFS queue), or BST bound checks

**Picture:** A branching org chart where each node either summarizes its reports (post-order DFS) or passes rules downward (pre-order DFS).

**Template:**
```python
def dfs(node):
    if not node:
        return 0
    left = dfs(node.left)
    right = dfs(node.right)
    return 1 + max(left, right)
```

**Typical Complexity:** `O(n)` time, `O(h)` space (`h` = tree height; `O(w)` for BFS width)

[All patterns](../README.md) · [Open notebook](10-trees.ipynb)

**Problems:**
- [ ] LC 226 · Invert Binary Tree *(Easy)*
- [ ] LC 104 · Maximum Depth of Binary Tree *(Easy)*
- [ ] LC 235 · Lowest Common Ancestor of a BST *(Medium)*
- [ ] LC 102 · Binary Tree Level Order Traversal *(Medium)*
- [ ] LC 98 · Validate Binary Search Tree *(Medium)*

**Common mistakes:**
- Validating a BST by only comparing `node.val` with immediate children instead of passing `(low, high)` ancestor bounds
- Forgetting to snapshot `len(queue)` before iterating a level in BFS
- Forgetting the `if not node:` base case
