# 09 · Heap / Top-K

**When to use:** top k, k-th largest/smallest, k closest, merge k sorted

**Picture:** A VIP room with k seats: the weakest sits by the door and is kicked out when it's full.

**Template:**
```python
heap = []
for x in nums:
    heapq.heappush(heap, x)
    if len(heap) > k:
        heapq.heappop(heap)        # drop the weakest
return heap[0]                      # k-th largest
```

[All patterns](../README.md)

**Problems:**
- [ ] [LC 215 · Kth Largest Element in an Array](0215_kth_largest_element_in_an_array.py)
- [ ] [LC 973 · K Closest Points to Origin](0973_k_closest_points_to_origin.py)

**Common mistakes:**
- Python's `heapq` is a MIN-heap: negate for max-heap
- k largest → min-heap; k smallest → max-heap

---

## LC 215 · Kth Largest Element in an Array (Medium)

**Pattern:** heap of size k, or quickselect

**Key logic:**
- **Min-heap of size k:** keep the k largest numbers seen so far. The heap's root is the smallest of them, which is the k-th largest. Push each number and pop when the size exceeds k.
- **Quickselect:** partition around a random pivot into `> pivot`, `== pivot` and `< pivot`, then recurse only into the side that contains rank k.

**Complexity:**
- Heap: O(n log k) time, O(k) space.
- Quickselect: O(n) average, O(n²) worst case (made unlikely by a random pivot).

**Pitfalls:** with many duplicates, a 2-way partition degrades, so use the 3-way version shown. Python's `heapq` is a **min**-heap.

---

**Code + tests:** [`0215_kth_largest_element_in_an_array.py`](0215_kth_largest_element_in_an_array.py)

---

## LC 973 · K Closest Points to Origin (Medium)

**Pattern:** max-heap of size k (the mirror image of 215)

**Key logic:** to keep the k *smallest* distances, use a **max**-heap of size k and evict the farthest point whenever it exceeds k. In Python, simulate a max-heap by negating the key. Compare squared distances, since no `sqrt` is needed.

**Complexity:** O(n log k) time, O(k) space. Quickselect gives O(n) average.

**Rule of thumb:** k largest → min-heap. k smallest → max-heap.

---

**Code + tests:** [`0973_k_closest_points_to_origin.py`](0973_k_closest_points_to_origin.py)
