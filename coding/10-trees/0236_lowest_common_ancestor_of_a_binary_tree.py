"""
LC 236 · Lowest Common Ancestor of a Binary Tree · Medium
https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/

Pattern:    DFS post-order, bubbling results up
Complexity: O(n) time, O(h) space.
"""
from common import TreeNode


def lowestCommonAncestor(root, p, q):
    if not root or root is p or root is q:
        return root
    l = lowestCommonAncestor(root.left, p, q)
    r = lowestCommonAncestor(root.right, p, q)
    return root if l and r else l or r


def test_lowest_common_ancestor_of_a_binary_tree():
    n5, n1, n4 = TreeNode(5), TreeNode(1), TreeNode(4)
    n5.right = TreeNode(2, TreeNode(7), n4)
    root = TreeNode(3, n5, n1)
    assert lowestCommonAncestor(root, n5, n1) is root
    assert lowestCommonAncestor(root, n5, n4) is n5
