# 04 · Prefix Sum (Prefix & Suffix)

**When to use:** subarray range queries, subarray sums equal to `k`, or left-and-right aggregate products/sums excluding index `i` without division

**Picture:** Pre-accumulated running totals from the left (and optionally from the right) so every excluded-self or range query resolves in `O(1)`.

**Template:**
```python
n = len(nums)
answer = [1] * n

prefix = 1
for i in range(n):
    answer[i] = prefix
    prefix *= nums[i]

suffix = 1
for i in range(n - 1, -1, -1):
    answer[i] *= suffix
    suffix *= nums[i]
```

**Typical Complexity:** `O(n)` time, `O(1)` extra space (or `O(n)` for range-query prefix array)

[All patterns](../README.md)

**Problems:**
- [x] [LC 238 · Product of Array Except Self](0238_product_of_array_except_self.py)
- [ ] LC 560 · Subarray Sum Equals K *(practice, no solution yet)*
- [ ] LC 303 · Range Sum Query - Immutable *(practice, no solution yet)*

**Common mistakes:**
- Updating `prefix` or `suffix` *before* writing into `answer[i]`, which includes `nums[i]` in its own result
- Dividing total product by `nums[i]`, which breaks on zeros and violates no-division constraints

---

## LC 238 · Product of Array Except Self (Medium)

**Pattern:** prefix & suffix products

**Key logic:** every `answer[i]` equals `(product of all elements left of i) * (product of all elements right of i)`. Write running `prefix` products directly into `answer` on a forward pass, then multiply by a running `suffix` product on a backward pass.

**Complexity:** O(n) time, O(1) extra space (excluding the returned `answer` array).

**Pitfalls / follow-ups:**
- Write `answer[i]` *before* multiplying `prefix *= nums[i]` / `suffix *= nums[i]` so index `i` is excluded.
- Handles zeros naturally without special branches: one zero yields all `0`s except at the zero's index; two or more zeros yield all `0`s.

---

**Code + tests:** [`0238_product_of_array_except_self.py`](0238_product_of_array_except_self.py)