# 07 · Intervals & Greedy

**When to use:** Overlapping ranges, scheduling/meeting conflicts, merging intervals, or inserting/sweeping `[start, end]` pairs in sorted order.

**Picture:** Line segments laid out from left to right along a timeline—once sorted by start, overlapping segments bunch together so you just stretch the rightmost end.

**Template:**
```python
intervals.sort(key=lambda iv: iv[0])
merged = [intervals[0][:]]

for start, end in intervals[1:]:
    if start <= merged[-1][1]:
        merged[-1][1] = max(merged[-1][1], end)
    else:
        merged.append([start, end])
```

**Typical Complexity:** `O(n log n)` time (sorting), `O(n)` space (output list)

[All patterns](../README.md) · [Open notebook](07-intervals.ipynb)

**Problems:**
- [x] [LC 56 · Merge Intervals](07-intervals.ipynb) — *sort by start and extend `merged[-1][1]` whenever `start <= merged[-1][1]`*
- [ ] LC 57 · Insert Interval *(practice, no solution yet)*
- [ ] LC 435 · Non-overlapping Intervals *(practice, no solution yet)*
- [ ] LC 252 · Meeting Rooms *(practice, no solution yet)*

**Common mistakes:**
- Using `merged[-1][1] = end` instead of `max(merged[-1][1], end)`, which shrinks an earlier wider interval like `[1, 10]` when `[2, 6]` overlaps it.
- Forgetting that touching intervals (`start == prev_end`, e.g., `[1, 4]` and `[4, 5]`) merge into `[1, 5]`.
- Mutating inner lists via `merged = [intervals[0]]` without slicing (`[:]`) when you don't want to touch the caller's list, or removing items from a list while iterating by index.
