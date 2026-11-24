# 10 · Trees (DFS / BFS)

**When to use:** anything on a binary tree: depth, levels, validation, ancestors

**Picture:** DFS: trust the recursion and combine children's answers. BFS: process one level at a time.

**Template:**
```python
def dfs(node):
    if not node: return 0
    return 1 + max(dfs(node.left), dfs(node.right))

q = deque([root])                  # BFS level by level
while q:
    for _ in range(len(q)): node = q.popleft() ...
```

[All patterns](../README.md)

**Problems:**
- [ ] [LC 104 · Maximum Depth of Binary Tree](0104_maximum_depth_of_binary_tree.py)
- [ ] [LC 102 · Binary Tree Level Order Traversal](0102_binary_tree_level_order_traversal.py)
- [ ] [LC 98 · Validate Binary Search Tree](0098_validate_binary_search_tree.py)
- [ ] [LC 236 · Lowest Common Ancestor of a Binary Tree](0236_lowest_common_ancestor_of_a_binary_tree.py)

**Common mistakes:**
- Validate BST: checking only the parent, not the full (lo, hi) range
- Missing the `if not node` base case

---

## LC 104 · Maximum Depth of Binary Tree (Easy)

**Pattern:** DFS, post-order ("answer from children")

**Key logic:** `depth(node) = 1 + max(depth(left), depth(right))`, with `depth(None) = 0`. This "trust the recursion" template solves most tree problems.

**Complexity:** O(n) time, O(h) recursion space (h = height: O(log n) if balanced, O(n) if skewed).

**Follow-up:** BFS and counting levels gives the same answer iteratively, with no recursion-depth limit.

---

**Code + tests:** [`0104_maximum_depth_of_binary_tree.py`](0104_maximum_depth_of_binary_tree.py)

---

## LC 102 · Binary Tree Level Order Traversal (Medium)

**Pattern:** BFS with a queue, processed level by level

**Key logic:** at the start of each loop, `len(q)` is exactly the number of nodes on the current level. Pop that many, record their values and enqueue their children.

**Complexity:** O(n) time, O(w) space (w = max width, up to n/2).

**Variants with the same skeleton:** zigzag (LC 103), right side view (LC 199), level averages (LC 637).

---

**Code + tests:** [`0102_binary_tree_level_order_traversal.py`](0102_binary_tree_level_order_traversal.py)

---

## LC 98 · Validate Binary Search Tree (Medium)

**Pattern:** DFS passing a valid range down

**Key logic:** every node must lie in an open interval `(lo, hi)` set by **all** its ancestors, not just its parent. Going left narrows `hi` to `node.val`; going right narrows `lo` to `node.val`.

**Complexity:** O(n) time, O(h) space.

**Classic trap:** checking only `left.val < node.val < right.val` fails on `[5,4,6,null,null,3,7]`, where 3 sits in the right subtree of 5. Duplicates are invalid, hence the strict `<`.

**Alternative:** an in-order traversal must be strictly increasing; track the previous value.

---

**Code + tests:** [`0098_validate_binary_search_tree.py`](0098_validate_binary_search_tree.py)

---

## LC 236 · Lowest Common Ancestor of a Binary Tree (Medium)

**Pattern:** DFS post-order, bubbling results up

**Key logic:** each call returns `p`, `q`, the LCA, or `None` for its subtree. If the current node *is* p or q, return it. Otherwise recurse both sides:
- both sides non-null → p and q are split here, so this node is the LCA
- only one side non-null → pass it upward.

**Complexity:** O(n) time, O(h) space.

**Why it works when p is an ancestor of q:** we return p as soon as we hit it and never look below. That's correct, because q is guaranteed to exist under p.

**Follow-up (BST, LC 235):** walk down from the root. Go left if both are smaller, right if both are larger; otherwise the current node is the answer. O(h).

---

**Code + tests:** [`0236_lowest_common_ancestor_of_a_binary_tree.py`](0236_lowest_common_ancestor_of_a_binary_tree.py)
