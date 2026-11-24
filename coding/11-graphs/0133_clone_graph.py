"""
LC 133 · Clone Graph · Medium
https://leetcode.com/problems/clone-graph/

Pattern:    graph traversal + hash map old→new
Complexity: O(V + E) time, O(V) space.
"""
from collections import deque
from common import Node


def cloneGraph(node):
    if not node:
        return None
    copies = {node: Node(node.val)}
    q = deque([node])
    while q:
        u = q.popleft()
        for v in u.neighbors:
            if v not in copies:
                copies[v] = Node(v.val)
                q.append(v)
            copies[u].neighbors.append(copies[v])
    return copies[node]


def test_clone_graph():
    a, b, c, d = Node(1), Node(2), Node(3), Node(4)
    a.neighbors = [b, d]; b.neighbors = [a, c]; c.neighbors = [b, d]; d.neighbors = [a, c]
    ca = cloneGraph(a)
    assert ca is not a and [n.val for n in ca.neighbors] == [2, 4] and ca.neighbors[0].neighbors[0] is ca
