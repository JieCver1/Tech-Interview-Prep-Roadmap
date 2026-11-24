# 02 · Two Pointers

**When to use:** sorted array, pairs/triplets with a target sum, palindromes

**Picture:** Squeeze from both ends: too small → move left up, too big → move right down.

**Template:**
```python
nums.sort()
l, r = 0, len(nums) - 1
while l < r:
    s = nums[l] + nums[r]
    if s == target: ...
    elif s < target: l += 1        # need bigger
    else: r -= 1                   # need smaller
```

[All patterns](README.md) · [Repo home](../README.md)

**Problems:**
- [ ] LC 15. 3Sum — explained below
- [ ] LC 11 Container With Most Water

**Common mistakes:**
- Inner loops starting at `a` instead of `a + 1` reuse the same element
- Forgetting to skip duplicates after sorting (`nums[i] == nums[i-1]`)

---

### 15. 3Sum (Medium)

**Pattern:** sort + two pointers

**Key logic:** sort the array. Fix `nums[i]`; the problem reduces to Two Sum on the sorted remainder with target `-nums[i]`, solved with pointers `l` and `r`:
- sum too small → `l += 1`
- sum too big → `r -= 1`
- equal → record it, then skip duplicates.

**Complexity:** O(n²) time. Space is O(1) apart from the sort (Python's sort uses O(n)).

**Pitfalls (where most bugs are):**
- Skip a duplicate anchor with `i > 0 and nums[i] == nums[i-1]`.
- After a hit, advance `l` past duplicates.
- Early exit: if `nums[i] > 0`, no triplet can sum to 0.

```python
def threeSum(nums):
    nums.sort()
    res = []
    for i in range(len(nums) - 2):
        if nums[i] > 0:
            break
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        l, r = i + 1, len(nums) - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if s < 0:
                l += 1
            elif s > 0:
                r -= 1
            else:
                res.append([nums[i], nums[l], nums[r]])
                l += 1
                while l < r and nums[l] == nums[l - 1]:
                    l += 1
                r -= 1
    return res
```
