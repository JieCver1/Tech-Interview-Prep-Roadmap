# 11 · Graphs

**When to use:** grids, connected components, dependencies, copying graphs

**Picture:** Flood fill: paint everything reachable, count how many times you start painting.

**Template:**
```python
seen = {start}; q = deque([start])
while q:
    u = q.popleft()
    for v in neighbors(u):
        if v not in seen:
            seen.add(v); q.append(v)
```

[All patterns](README.md) · [Repo home](../README.md)

**Problems:**
- [ ] LC 200. Number of Islands — explained below
- [ ] LC 207. Course Schedule — explained below
- [ ] LC 133. Clone Graph — explained below
- [ ] LC 994 Rotting Oranges

**Common mistakes:**
- Marking visited on pop instead of on push (duplicates)
- Recursion depth on big grids → use an explicit stack

---

### 200. Number of Islands (Medium)

**Pattern:** grid flood fill (DFS/BFS), counting connected components

**Key logic:** scan every cell. Each time you hit an unvisited `'1'`, you've found a new island: count it, then flood-fill to "sink" its whole component so it isn't counted again.

**Complexity:** O(R·C) time. Space is O(R·C) in the worst case for the stack.

**Pitfalls:**
- Mark a cell visited **when you push it**, not when you pop it, or cells get pushed twice.
- Recursive DFS can hit Python's recursion limit on large grids, which is why the code uses an explicit stack.
- If mutating the input isn't allowed, use a `visited` set.
- Union-Find is an alternative (good for the streaming follow-up, LC 305).

```python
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
```

---

### 207. Course Schedule (Medium)

**Pattern:** topological sort (Kahn's BFS) = cycle detection in a directed graph

**Key logic:** courses are nodes and the pair `[a, b]` is an edge b→a. Repeatedly take a course with in-degree 0 (no remaining prerequisites) and "complete" it, decrementing its neighbours' in-degrees. If every course gets completed, there's no cycle.

**Complexity:** O(V + E) time and space.

**Alternative:** DFS with 3 colours (0 = unvisited, 1 = on the current path, 2 = done). Reaching a node coloured 1 means a cycle.

**Follow-up (LC 210):** return the order. It's the sequence in which nodes are popped.

```python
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
```

---

### 133. Clone Graph (Medium)

**Pattern:** graph traversal + hash map old→new

**Key logic:** the map `original → copy` does two jobs: it is the **visited set** (prevents infinite loops on cycles), and it lets you wire copied neighbours to the right copies. Create the copy when you first discover a node, then connect the edges as you process each node.

**Complexity:** O(V + E) time, O(V) space.

**Pitfalls:**
- Create the copy *on discovery*, not on processing, to avoid duplicates.
- Handle `None` input.

```python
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
```
