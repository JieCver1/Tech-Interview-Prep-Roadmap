"""
LC 98 · Validate Binary Search Tree · Medium
https://leetcode.com/problems/validate-binary-search-tree/

Pattern:    DFS passing a valid range down
Complexity: O(n) time, O(h) space.
"""
from common import TreeNode


def isValidBST(root, lo=float('-inf'), hi=float('inf')):
    if not root:
        return True
    if not (lo < root.val < hi):
        return False
    return isValidBST(root.left, lo, root.val) and isValidBST(root.right, root.val, hi)


def test_validate_binary_search_tree():
    assert isValidBST(TreeNode(2, TreeNode(1), TreeNode(3)))
    assert not isValidBST(TreeNode(5, TreeNode(1), TreeNode(4, TreeNode(3), TreeNode(6))))
    assert not isValidBST(TreeNode(5, TreeNode(4), TreeNode(6, TreeNode(3), TreeNode(7))))
    assert not isValidBST(TreeNode(1, TreeNode(1)))
