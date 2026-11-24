"""Trees — tested Python solutions. Run tests with: python -m pytest tests/"""
import heapq, random
from collections import defaultdict, Counter, deque, OrderedDict
from solutions.structures import ListNode, TreeNode, Node

# LC 104
def maxDepth(root):
    if not root:
        return 0
    return 1 + max(maxDepth(root.left), maxDepth(root.right))


# LC 102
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


# LC 98
def isValidBST(root, lo=float('-inf'), hi=float('inf')):
    if not root:
        return True
    if not (lo < root.val < hi):
        return False
    return isValidBST(root.left, lo, root.val) and isValidBST(root.right, root.val, hi)


# LC 236
def lowestCommonAncestor(root, p, q):
    if not root or root is p or root is q:
        return root
    l = lowestCommonAncestor(root.left, p, q)
    r = lowestCommonAncestor(root.right, p, q)
    return root if l and r else l or r
