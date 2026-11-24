# 08 · Binary Search

**When to use:** sorted (or rotated) input, "find in O(log n)", search on the answer

**Picture:** Halve the search space every step: one half can always be thrown away.

**Template:**
```python
l, r = 0, len(a) - 1
while l <= r:
    m = (l + r) // 2
    if a[m] == t: return m
    if a[m] < t: l = m + 1
    else: r = m - 1
return -1
```

[All patterns](README.md) · [Repo home](../README.md)

**Problems:**
- [ ] LC 33. Search in Rotated Sorted Array — explained below
- [ ] LC 704 Binary Search
- [ ] LC 74 Search a 2D Matrix

**Common mistakes:**
- `<` vs `<=` in the loop condition
- Rotated array: use `nums[l] <= nums[m]` to find the sorted half

---

### 33. Search in Rotated Sorted Array (Medium)

**Pattern:** modified binary search

**Key logic:** at any `mid`, **at least one half is sorted**. Check which one: if `nums[l] <= nums[m]`, the left half is sorted. If the target lies inside the sorted half's range, search there; otherwise search the other half.

**Complexity:** O(log n) time, O(1) space.

**Pitfalls:**
- Use `<=` in `nums[l] <= nums[m]`, which matters when `l == m` (2-element arrays like `[3,1]`).
- The range checks are half-open on the `mid` side, because `nums[m]` was already checked.
- Follow-up with duplicates (LC 81): when `nums[l] == nums[m] == nums[r]`, shrink both ends. The worst case becomes O(n).

```python
def search(nums, target):
    l, r = 0, len(nums) - 1
    while l <= r:
        m = (l + r) // 2
        if nums[m] == target:
            return m
        if nums[l] <= nums[m]:  # left half sorted
            if nums[l] <= target < nums[m]:
                r = m - 1
            else:
                l = m + 1
        else:                   # right half sorted
            if nums[m] < target <= nums[r]:
                l = m + 1
            else:
                r = m - 1
    return -1
```
