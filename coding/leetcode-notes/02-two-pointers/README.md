# 02 · Two Pointers

**When to use:** sorted arrays, palindrome/symmetry checks, or shrinking a search space from both ends (`left`, `right`) in-place without `O(n)` extra memory

**Picture:** Two fingers starting at opposite ends of a line, walking inward until they meet in the middle.

**Template:**
```python
left, right = 0, len(s) - 1
while left < right:
    while left < right and not s[left].isalnum():
        left += 1
    while left < right and not s[right].isalnum():
        right -= 1
    if s[left].lower() != s[right].lower():
        return False
    left += 1
    right -= 1
return True
```

**Typical Complexity:** `O(n)` time, `O(1)` space

[All patterns](../README.md) · [Open notebook](02-two-pointers.ipynb)

**Problems:**
- [x] [LC 125 · Valid Palindrome](02-two-pointers.ipynb)
- [ ] LC 167 · Two Sum II - Input Array Is Sorted *(practice, no solution yet)*
- [ ] LC 15 · 3Sum *(practice, no solution yet)*
- [ ] LC 11 · Container With Most Water *(practice, no solution yet)*

**Common mistakes:**
- Forgetting `left < right` inside inner skipping loops, causing an `IndexError` on strings with no valid characters (e.g., `" "`)
- Using `left <= right` when the center character (`left == right`) does not need comparison

---

## LC 125 · Valid Palindrome (Easy)

**Pattern:** two pointers (opposite ends) / string filtering

**Key logic:** place `left = 0` and `right = len(s) - 1`. Skip non-alphanumeric characters in-place from both ends and compare `s[left].lower() == s[right].lower()` until the pointers meet. Filtering into a cleaned list and comparing `clean_s == clean_s[::-1]` also works in O(n) time, but allocates O(n) extra space.

**Complexity:** O(n) time, O(1) space (two pointers). O(n) time, O(n) space (filtered list).

**Pitfalls / follow-ups:**
- Numbers count as alphanumeric (`isalnum()` is `True` for `'0'-'9'`), so `"0P"` returns `False`.
- Always guard inner skipping loops with `left < right` so inputs with only punctuation/spaces (`" "`) don't go out of bounds.

---

**Code + tests:** [`02-two-pointers.ipynb`](02-two-pointers.ipynb)