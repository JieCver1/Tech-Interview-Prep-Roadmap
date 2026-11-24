"""
LC 102 · Binary Tree Level Order Traversal · Medium
https://leetcode.com/problems/binary-tree-level-order-traversal/

Pattern:    BFS with a queue, processed level by level
Complexity: O(n) time, O(w) space (w = max width, up to n/2).
"""
from collections import deque
from common import TreeNode


def levelOrder(root):
    if not root:
        return []
    res, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            n = q.popleft()
            level.append(n.val)
            if n.left: q.append(n.left)
            if n.right: q.append(n.right)
        res.append(level)
    return res


def test_binary_tree_level_order_traversal():
    t = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert levelOrder(t) == [[3],[9,20],[15,7]] and levelOrder(None) == []
