"""
LC 207 · Course Schedule · Medium
https://leetcode.com/problems/course-schedule/

Pattern:    topological sort (Kahn's BFS) = cycle detection in a directed graph
Complexity: O(V + E) time and space.
"""
from collections import deque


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


def test_course_schedule():
    assert canFinish(2, [[1,0]])
    assert not canFinish(2, [[1,0],[0,1]])
