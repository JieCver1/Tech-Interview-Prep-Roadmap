# 11 · Graphs

**When to use:** grid connected components (DFS/BFS flood fill), shortest path in unweighted graphs (BFS), cycle detection / course ordering (topological sort)

**Picture:** Cities connected by roads—mark every city `visited` the moment you enqueue or enter it so you never walk in circles.

**Template:**
```python
from collections import deque

q = deque([start])
visited = {start}
while q:
    node = q.popleft()
    for nei in adj[node]:
        if nei not in visited:
            visited.add(nei)
            q.append(nei)
```

**Typical Complexity:** `O(V + E)` time, `O(V)` space (or `O(R * C)` for grids)

[All patterns](../README.md) · [Open notebook](11-graphs.ipynb)

**Problems:**
- [ ] LC 200 · Number of Islands *(Medium)*
- [ ] LC 133 · Clone Graph *(Medium)*
- [ ] LC 207 · Course Schedule *(Medium)*
- [ ] LC 417 · Pacific Atlantic Water Flow *(Medium)*
- [ ] LC 994 · Rotting Oranges *(Medium)*

**Common mistakes:**
- Marking a node visited when *popping* from BFS queue instead of when *pushing*, causing duplicate enqueues
- Forgetting bounds checks `0 <= nr < R and 0 <= nc < C` on grid neighbors
- Using a single `visited` set instead of 3-state coloring (or Kahn's in-degree) for cycle detection in directed graphs
