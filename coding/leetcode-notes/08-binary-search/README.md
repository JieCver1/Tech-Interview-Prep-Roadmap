# 08 · Binary Search

**When to use:** sorted arrays, rotated sorted arrays, or minimizing/maximizing a monotonic answer (binary search on the answer space)

**Picture:** Opening a dictionary to the middle and throwing away the half that cannot contain the target.

**Template:**
```python
lo, hi = 0, len(nums) - 1
while lo <= hi:
    mid = (lo + hi) // 2
    if nums[mid] == target:
        return mid
    elif nums[mid] < target:
        lo = mid + 1
    else:
        hi = mid - 1
return -1
```

**Typical Complexity:** `O(log n)` time, `O(1)` space (or `O(n log M)` for binary search on the answer)

[All patterns](../README.md) · [Open notebook](08-binary-search.ipynb)

**Problems:**
- [ ] LC 704 · Binary Search *(Easy)*
- [ ] LC 74 · Search a 2D Matrix *(Medium)*
- [ ] LC 875 · Koko Eating Bananas *(Medium)*
- [ ] LC 33 · Search in Rotated Sorted Array *(Medium)*

**Common mistakes:**
- Mixing inclusive (`lo <= hi`, `hi = mid - 1`) and half-open (`lo < hi`, `hi = mid`) loop invariants → infinite loop
- Not checking which half is sorted first in rotated array search (LC 33)
- Setting wrong `lo`/`hi` bounds for binary search on the answer (e.g., `lo = max(tasks)` vs `1`)
