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

[All patterns](README.md) · [Repo home](../README.md)

**Problems:**
- [ ] LC 215. Kth Largest Element in an Array — explained below
- [ ] LC 973. K Closest Points to Origin — explained below

**Common mistakes:**
- Python's `heapq` is a MIN-heap: negate for max-heap
- k largest → min-heap; k smallest → max-heap

---

### 215. Kth Largest Element in an Array (Medium)

**Pattern:** heap of size k, or quickselect

**Key logic:**
- **Min-heap of size k:** keep the k largest numbers seen so far. The heap's root is the smallest of them, which is the k-th largest. Push each number and pop when the size exceeds k.
- **Quickselect:** partition around a random pivot into `> pivot`, `== pivot` and `< pivot`, then recurse only into the side that contains rank k.

**Complexity:**
- Heap: O(n log k) time, O(k) space.
- Quickselect: O(n) average, O(n²) worst case (made unlikely by a random pivot).

**Pitfalls:** with many duplicates, a 2-way partition degrades, so use the 3-way version shown. Python's `heapq` is a **min**-heap.

```python
def findKthLargest(nums, k):
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]

def findKthLargestQS(nums, k):
    pivot = random.choice(nums)
    big = [x for x in nums if x > pivot]
    eq = [x for x in nums if x == pivot]
    small = [x for x in nums if x < pivot]
    if k <= len(big):
        return findKthLargestQS(big, k)
    if k <= len(big) + len(eq):
        return pivot
    return findKthLargestQS(small, k - len(big) - len(eq))
```

---

### 973. K Closest Points to Origin (Medium)

**Pattern:** max-heap of size k (the mirror image of 215)

**Key logic:** to keep the k *smallest* distances, use a **max**-heap of size k and evict the farthest point whenever it exceeds k. In Python, simulate a max-heap by negating the key. Compare squared distances, since no `sqrt` is needed.

**Complexity:** O(n log k) time, O(k) space. Quickselect gives O(n) average.

**Rule of thumb:** k largest → min-heap. k smallest → max-heap.

```python
def kClosest(points, k):
    heap = []
    for x, y in points:
        heapq.heappush(heap, (-(x*x + y*y), x, y))
        if len(heap) > k:
            heapq.heappop(heap)
    return [[x, y] for _, x, y in heap]
```
