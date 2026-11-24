# 03 · Sliding Window

**When to use:** longest/shortest **contiguous** substring or subarray with a condition

**Picture:** A rubber band: the right end always stretches, the left end catches up only when needed.

**Template:**
```python
left = 0; best = 0; window = set()
for right in range(len(s)):
    while s[right] in window:        # invalid → shrink
        window.remove(s[left]); left += 1
    window.add(s[right])
    best = max(best, right - left + 1)
```

[All patterns](README.md) · [Repo home](../README.md)

**Problems:**
- [ ] LC 3. Longest Substring Without Repeating Characters — explained below
- [ ] LC 424 Longest Repeating Character Replacement

**Common mistakes:**
- Comparing only with the previous character (misses `"aba"`)
- Dict-jump version without `last[c] >= left` → left moves backwards

---

### 3. Longest Substring Without Repeating Characters (Medium)

**Pattern:** sliding window

**Key logic:** keep a window `[left, r]` with no duplicates. Store the last index of each character. When `s[r]` was already seen *inside the window*, jump `left` to `last[c] + 1`. The window never shrinks past a valid state, so each index is processed once.

**Complexity:** O(n) time, O(min(n, alphabet)) space.

**Pitfalls:** the condition `last[c] >= left` is essential. Without it, `"abba"` breaks: at the final `a`, `left` would jump backwards. A `set` + `while` shrink version also works and is O(n) amortized.

**General sliding-window template:** expand `r` → while the window is invalid, shrink `left` → update the answer.

```python
def lengthOfLongestSubstring(s):
    last, left, best = {}, 0, 0
    for r, c in enumerate(s):
        if c in last and last[c] >= left:
            left = last[c] + 1
        last[c] = r
        best = max(best, r - left + 1)
    return best
```
