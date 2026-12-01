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

[All patterns](../README.md)

**Problems:**
- [ ] [LC 200 · Number of Islands](0200_number_of_islands.py)
- [ ] [LC 207 · Course Schedule](0207_course_schedule.py)
- [ ] [LC 133 · Clone Graph](0133_clone_graph.py)
- [ ] LC 994 · Rotting Oranges _(practice, no solution yet)_

**Common mistakes:**
- Marking visited on pop instead of on push (duplicates)
- Recursion depth on big grids → use an explicit stack

---

## LC 200 · Number of Islands (Medium)

**Pattern:** grid flood fill (DFS/BFS), counting connected components

**Key logic:** scan every cell. Each time you hit an unvisited `'1'`, you've found a new island: count it, then flood-fill to "sink" its whole component so it isn't counted again.

**Complexity:** O(R·C) time. Space is O(R·C) in the worst case for the stack.

**Pitfalls:**
- Mark a cell visited **when you push it**, not when you pop it, or cells get pushed twice.
- Recursive DFS can hit Python's recursion limit on large grids, which is why the code uses an explicit stack.
- If mutating the input isn't allowed, use a `visited` set.
- Union-Find is an alternative (good for the streaming follow-up, LC 305).

---

**Code + tests:** [`0200_number_of_islands.py`](0200_number_of_islands.py)

---

## LC 207 · Course Schedule (Medium)

**Pattern:** topological sort (Kahn's BFS) = cycle detection in a directed graph

**Key logic:** courses are nodes and the pair `[a, b]` is an edge b→a. Repeatedly take a course with in-degree 0 (no remaining prerequisites) and "complete" it, decrementing its neighbours' in-degrees. If every course gets completed, there's no cycle.

**Complexity:** O(V + E) time and space.

**Alternative:** DFS with 3 colours (0 = unvisited, 1 = on the current path, 2 = done). Reaching a node coloured 1 means a cycle.

**Follow-up (LC 210):** return the order. It's the sequence in which nodes are popped.

---

**Code + tests:** [`0207_course_schedule.py`](0207_course_schedule.py)

---

## LC 133 · Clone Graph (Medium)

**Pattern:** graph traversal + hash map old→new

**Key logic:** the map `original → copy` does two jobs: it is the **visited set** (prevents infinite loops on cycles), and it lets you wire copied neighbours to the right copies. Create the copy when you first discover a node, then connect the edges as you process each node.

**Complexity:** O(V + E) time, O(V) space.

**Pitfalls:**
- Create the copy *on discovery*, not on processing, to avoid duplicates.
- Handle `None` input.

---

**Code + tests:** [`0133_clone_graph.py`](0133_clone_graph.py)
