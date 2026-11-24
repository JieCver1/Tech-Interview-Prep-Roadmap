# Patterns

Learn them in this order. Each page has: when to use it, a template, a picture to remember it, problems, common mistakes and full explanations.

| # | Pattern |
|---|---|
| 01 | [Hash Map](01-hash-map.md) |
| 02 | [Two Pointers](02-two-pointers.md) |
| 03 | [Sliding Window](03-sliding-window.md) |
| 04 | [Prefix / Suffix Sums](04-prefix-sum.md) |
| 05 | [Stack](05-stack.md) |
| 06 | [Linked List](06-linked-list.md) |
| 07 | [Intervals](07-intervals.md) |
| 08 | [Binary Search](08-binary-search.md) |
| 09 | [Heap / Top-K](09-heap.md) |
| 10 | [Trees (DFS / BFS)](10-trees.md) |
| 11 | [Graphs](11-graphs.md) |
| 12 | [Design Classes](12-design.md) |

## Which pattern? (signal → pattern)

| Signal in the problem | Pattern | Problems |
|---|---|---|
| "find pair / seen before / count" | Hash map | 1, 49, 347, 380, 1396 |
| "contiguous substring/subarray with constraint" | Sliding window | 3 |
| sorted array, pairs/triplets | Two pointers | 15 |
| "every element except itself", running totals | Prefix / suffix | 238 |
| matching brackets, nested structure, "undo" | Stack | 20, 155, 394 |
| linked list rewiring | Pointers + dummy node | 206, 21 |
| cycle / middle of list | Fast & slow pointers | 141 |
| overlapping ranges | Sort by start + sweep | 56 |
| O(1) get + O(1) evict by recency | Hash map + doubly linked list | 146 |
| tree: answer from children | DFS (post-order) | 104, 236 |
| tree: answer per level | BFS with queue | 102 |
| tree: constraint from ancestors | DFS passing bounds down | 98 |
| grid connected components | DFS/BFS flood fill | 200 |
| dependencies / ordering / cycle in directed graph | Topological sort (Kahn) | 207 |
| deep copy of graph / pointer structure | Hash map old→new | 133, 138 |
| "k-th largest / k closest / top k" | Heap of size k (or quickselect) | 215, 973, 347 |
| sorted but rotated, O(log n) | Modified binary search | 33 |

**Universal interview flow:** clarify input (empty? duplicates? negatives?) → state brute force + complexity → state the insight → code → walk through one example → state complexity → edge cases.


## Complexity of every core problem

| # | Problem | Time | Space |
|---|---|---|---|
| 1 | Two Sum | O(n) | O(n) |
| 49 | Group Anagrams | O(n·k) | O(n·k) |
| 347 | Top K Frequent | O(n) bucket | O(n) |
| 238 | Product Except Self | O(n) | O(1) extra |
| 3 | Longest Substring | O(n) | O(Σ) |
| 15 | 3Sum | O(n²) | O(1) extra |
| 20 | Valid Parentheses | O(n) | O(n) |
| 155 | Min Stack | O(1) ops | O(n) |
| 206 | Reverse List | O(n) | O(1) |
| 21 | Merge Two Lists | O(n+m) | O(1) |
| 141 | List Cycle | O(n) | O(1) |
| 56 | Merge Intervals | O(n log n) | O(n) |
| 394 | Decode String | O(out) | O(out) |
| 146 | LRU Cache | O(1) ops | O(cap) |
| 1396 | Underground System | O(1) ops | O(riders + routes) |
| 104 | Max Depth | O(n) | O(h) |
| 102 | Level Order | O(n) | O(w) |
| 98 | Validate BST | O(n) | O(h) |
| 236 | LCA | O(n) | O(h) |
| 200 | Islands | O(R·C) | O(R·C) |
| 207 | Course Schedule | O(V+E) | O(V+E) |
| 133 | Clone Graph | O(V+E) | O(V) |
| 215 | Kth Largest | O(n log k) / O(n) avg | O(k) |
| 973 | K Closest | O(n log k) | O(k) |
| 33 | Rotated Search | O(log n) | O(1) |
| 380 | RandomizedSet | O(1) avg | O(n) |
| 138 | Copy Random List | O(n) | O(n) |
