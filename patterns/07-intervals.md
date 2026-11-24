# 07 · Intervals

**When to use:** overlapping ranges, meetings, merging

**Picture:** Sort by start, then sweep left to right extending the last block.

**Template:**
```python
intervals.sort(key=lambda x: x[0])
res = []
for s, e in intervals:
    if res and s <= res[-1][1]:
        res[-1][1] = max(res[-1][1], e)
    else:
        res.append([s, e])
```

[All patterns](README.md) · [Repo home](../README.md)

**Problems:**
- [ ] LC 56. Merge Intervals — explained below
- [ ] LC 57 Insert Interval
- [ ] LC 435 Non-overlapping Intervals

**Common mistakes:**
- Forgetting `max` when extending (`[1,10],[2,3]`)

---

### 56. Merge Intervals (Medium)

**Pattern:** sort by start, then sweep

**Key logic:** after sorting by start, any interval that overlaps the last merged interval must be adjacent to it. If `start <= last.end`, extend the end with `max` (the new interval may sit fully inside). Otherwise start a new interval.

**Complexity:** O(n log n) time (from the sort), O(n) output space.

**Pitfalls:**
- Use `max` for the end: `[1,10],[2,3]` must stay `[1,10]`.
- Touching intervals `[1,4],[4,5]` merge here because the check is `<=`.

```python
def merge(intervals):
    intervals.sort(key=lambda x: x[0])
    res = []
    for s, e in intervals:
        if res and s <= res[-1][1]:
            res[-1][1] = max(res[-1][1], e)
        else:
            res.append([s, e])
    return res
```
