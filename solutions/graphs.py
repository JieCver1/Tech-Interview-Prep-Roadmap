"""Graphs — tested Python solutions. Run tests with: python -m pytest tests/"""
import heapq, random
from collections import defaultdict, Counter, deque, OrderedDict
from solutions.structures import ListNode, TreeNode, Node

# LC 200
def numIslands(grid):
    R, C = len(grid), len(grid[0])
    def sink(r, c):
        stack = [(r, c)]
        grid[r][c] = '0'
        while stack:
            r, c = stack.pop()
            for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
                if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == '1':
                    grid[nr][nc] = '0'
                    stack.append((nr, nc))
    count = 0
    for r in range(R):
        for c in range(C):
            if grid[r][c] == '1':
                count += 1
                sink(r, c)
    return count


# LC 207
def canFinish(numCourses, prerequisites):
    adj = [[] for _ in range(numCourses)]
    indeg = [0] * numCourses
    for a, b in prerequisites:  # b -> a
        adj[b].append(a)
        indeg[a] += 1
    q = deque(i for i in range(numCourses) if indeg[i] == 0)
    done = 0
    while q:
        u = q.popleft()
        done += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return done == numCourses


# LC 133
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
