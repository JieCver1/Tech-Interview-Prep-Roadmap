# 09 · Heap

**When to use:** top-k / k-th largest or smallest elements, streaming medians, or repeatedly popping the current minimum/maximum

**Picture:** A VIP waiting room of size `k` where the smallest (or largest) element is always standing right by the exit door.

**Template:**
```python
import heapq

heap = []  # min-heap by default; negate values for a max-heap
for x in nums:
    heapq.heappush(heap, x)
    if len(heap) > k:
        heapq.heappop(heap)
return heap[0]
```

**Typical Complexity:** `O(n log k)` time, `O(k)` space

[All patterns](../README.md) · [Open notebook](09-heap.ipynb)

**Problems:**
- [ ] LC 703 · Kth Largest Element in a Stream *(Easy)*
- [ ] LC 215 · Kth Largest Element in an Array *(Medium)*
- [ ] LC 973 · K Closest Points to Origin *(Medium)*
- [ ] LC 621 · Task Scheduler *(Medium)*

**Common mistakes:**
- Forgetting Python's `heapq` is a **min-heap** (negate keys when you need a max-heap)
- Pushing uncomparable objects as the second element of a tuple when priorities tie
- Sorting the whole array in `O(n log n)` when a size-`k` heap gives `O(n log k)`
