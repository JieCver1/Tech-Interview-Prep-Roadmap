"""
LC 104 · Maximum Depth of Binary Tree · Easy
https://leetcode.com/problems/maximum-depth-of-binary-tree/

Pattern:    DFS, post-order ("answer from children")
Complexity: O(n) time, O(h) recursion space (h = height: O(log n) if balanced, O(n) if skewed).
"""
from common import TreeNode


def maxDepth(root):
    if not root:
        return 0
    return 1 + max(maxDepth(root.left), maxDepth(root.right))


def test_maximum_depth_of_binary_tree():
    t = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert maxDepth(t) == 3 and maxDepth(None) == 0
