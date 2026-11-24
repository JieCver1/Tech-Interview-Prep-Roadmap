# 04 · Prefix / Suffix Sums

**When to use:** subarray sums, "everything except me", range queries

**Picture:** A running total: any range is just the difference of two totals.

**Template:**
```python
pre = [0]
for x in nums:
    pre.append(pre[-1] + x)
# sum of nums[i:j] = pre[j] - pre[i]
```

[All patterns](README.md) · [Repo home](../README.md)

**Problems:**
- [ ] LC 238. Product of Array Except Self — explained below
- [ ] LC 560 Subarray Sum Equals K
- [ ] LC 525 Contiguous Array

**Common mistakes:**
- Writing `res[i] = pre` after updating `pre` (off by one)
- Using division (breaks on zeros)

---

### 238. Product of Array Except Self (Medium)

**Pattern:** prefix / suffix products

**Key logic:** `answer[i] = (product of everything left of i) × (product of everything right of i)`. Pass 1 (left→right) writes the prefix product into `res`. Pass 2 (right→left) multiplies in a running suffix product. No division is needed, so zeros are handled automatically.

**Complexity:** O(n) time, O(1) extra space (the output array doesn't count).

**Pitfalls:** division is forbidden by the problem, and it breaks on zeros anyway. Write `res[i] = pre` **before** updating `pre`.

```python
def productExceptSelf(nums):
    n = len(nums)
    res = [1] * n
    pre = 1
    for i in range(n):
        res[i] = pre
        pre *= nums[i]
    suf = 1
    for i in range(n - 1, -1, -1):
        res[i] *= suf
        suf *= nums[i]
    return res
```
