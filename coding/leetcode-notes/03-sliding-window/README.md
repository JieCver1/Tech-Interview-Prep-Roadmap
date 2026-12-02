# 03 · Sliding Window

**When to use:** contiguous subarrays or substrings asking for longest, shortest, max, or min under a condition

**Picture:** A resizable frame sliding left-to-right across a tape, stretching when valid and shrinking from the left when invalid.

**Template:**
```python
left = 0
best = 0
last_seen = {}

for right, ch in enumerate(s):
    if ch in last_seen and last_seen[ch] >= left:
        left = last_seen[ch] + 1
    last_seen[ch] = right
    best = max(best, right - left + 1)
```

**Typical Complexity:** `O(n)` time, `O(1)` to `O(k)` space

[All patterns](../README.md)

**Problems:**
- [x] [LC 3 · Longest Substring Without Repeating Characters](0003_longest_substring_without_repeating_characters.py)
- [x] [LC 121 · Best Time to Buy and Sell Stock](0121_best_time_to_buy_and_sell_stock.py)
- [ ] LC 424 · Longest Repeating Character Replacement *(practice, no solution yet)*
- [ ] LC 567 · Permutation in String *(practice, no solution yet)*

**Common mistakes:**
- Jumping `left` backward by forgetting `last_seen[ch] >= left` (e.g., `"abba"`)
- Confusing contiguous **substrings/subarrays** (`right - left + 1`) with non-contiguous **subsequences**
- Off-by-one window size: inclusive `[left, right]` always has length `right - left + 1`

---

## LC 3 · Longest Substring Without Repeating Characters (Medium)

**Pattern:** sliding window (variable size + hash map / hash set)

**Key logic:** expand `right` across `s` while keeping all characters in `s[left..right]` unique. Storing each character's latest index in `last_seen` lets `left` jump directly to `last_seen[ch] + 1` in O(1) whenever `ch` repeats inside the active window (alternatively, maintain a `seen` set and shrink `left` one step at a time while `s[right] in seen`).

**Complexity:** O(n) time, O(min(n, charset)) space (both index-jump map and `seen` set).

**Pitfalls / follow-ups:**
- Always check `last_seen[ch] >= left` (or `left = max(left, last_seen[ch] + 1)`) so stale occurrences before `left` don't move `left` backward.
- Empty string `""` returns `0`; whitespace counts as a valid character (`" "` returns `1`).

---

**Code + tests:** [`0003_longest_substring_without_repeating_characters.py`](0003_longest_substring_without_repeating_characters.py)

---

## LC 121 · Best Time to Buy and Sell Stock (Easy)

**Pattern:** sliding window / one-pass greedy (running minimum)

**Key logic:** to maximize profit when selling on day `j`, the optimal buy day must be the minimum price seen in `[0..j-1]`. Track `cheapest` as the lowest price encountered so far and update `max_p` with `price - cheapest` in a single pass.

**Complexity:** O(n) time, O(1) space. Brute force checking all `(i, j)` pairs is O(n²).

**Pitfalls / follow-ups:**
- Must buy before selling (`i < j`), so `max(prices) - min(prices)` fails on descending arrays like `[7, 6, 4, 3, 1]` (must return `0`).
- Follow-up (LC 122 · Best Time to Buy and Sell Stock II): if unlimited transactions are allowed, sum every positive upward delta `max(0, prices[i] - prices[i - 1])`.

---

**Code + tests:** [`0121_best_time_to_buy_and_sell_stock.py`](0121_best_time_to_buy_and_sell_stock.py)