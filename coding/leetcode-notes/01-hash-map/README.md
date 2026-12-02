# 01 · Hash Map

**When to use:** "have I seen it?", counting, grouping, find a pair

**Picture:** A labelled drawer per key: you open the right drawer instantly instead of searching every drawer.

**Template:**
```python
seen = {}
for i, x in enumerate(nums):
    if target - x in seen:          # look up in O(1)
        return [seen[target - x], i]
    seen[x] = i                      # remember it
```

[All patterns](../README.md)

**Problems:**
- [x] [LC 1 · Two Sum](0001_two_sum.py)
- [x] [LC 49 · Group Anagrams](0049_group_anagrams.py)
- [x] [LC 128 · Longest Consecutive Sequence](0128_longest_consecutive_sequence.py)
- [x] [LC 217 · Contains Duplicate](0217_contains_duplicate.py)
- [x] [LC 242 · Valid Anagram](0242_valid_anagram.py)
- [x] [LC 347 · Top K Frequent Elements](0347_top_k_frequent_elements.py)
- [x] [LC 819 · Most Common Word](0819_most_common_word.py)

**Common mistakes:**
- Using `[]` (list) instead of `{}` (dict) or `set()`, turning O(1) lookups into O(n) scans
- `count[x] = +1` sets to 1; use `count.get(x, 0) + 1` or `Counter`
- Lists aren't hashable → use `tuple(...)` as a key
- In `LC 128`, iterating over `nums` instead of `set(nums)` repeats inner walks on duplicates

---

## LC 1 · Two Sum (Easy)

**Pattern:** hash map (complement lookup)

**Key logic:** for each `x`, the partner we need is `target - x`. Instead of searching for it (O(n)), remember every number already seen in a map `value → index`. Check *before* inserting, so an element can't pair with itself.

**Complexity:** O(n) time, O(n) space. Brute force is O(n²).

**Pitfalls / follow-ups:**
- Check-then-insert order handles `[3,3], target 6`.
- If the array is **sorted**, use two pointers for O(1) space (that's LC 167).
- If asked for all pairs or a count, the same map works but stores counts.

---

**Code + tests:** [`0001_two_sum.py`](0001_two_sum.py)

---

## LC 49 · Group Anagrams (Medium)

**Pattern:** hash map with a canonical key

**Key logic:** anagrams share the same letter multiset. Turn each word into a key that is identical for all its anagrams, then group by key. Two key choices:
- `''.join(sorted(s))`: O(k log k) per word, simplest to write.
- 26-length count tuple: O(k) per word, the optimal one.

**Complexity:** O(n·k) with the count key (n words, max length k). O(n·k log k) with the sorted key. O(n·k) space.

**Pitfalls:** lists aren't hashable, so convert the count to a `tuple`. If the input is unicode rather than a–z, use the sorted key or `Counter` frozen into a tuple.

---

**Code + tests:** [`0049_group_anagrams.py`](0049_group_anagrams.py)

---

## LC 128 · Longest Consecutive Sequence (Medium)

**Pattern:** hash set (sequence start detection)

**Key logic:** convert `nums` into `num_set` for O(1) lookups. Only start counting upward (`while (current_num + 1) in num_set`) when `(num - 1) not in num_set`—meaning `num` is the true start of a sequence. Each element is visited at most twice across the entire run.

**Complexity:** O(n) time, O(n) space. Sorting is O(n log n) time, O(1) extra space.

**Pitfalls / follow-ups:**
- Loop over `num_set` rather than `nums` so duplicate values don't trigger redundant inner walks.
- Empty list `[]` returns `0`; single-element list `[x]` returns `1`.

---

**Code + tests:** [`0128_longest_consecutive_sequence.py`](0128_longest_consecutive_sequence.py)

---

## LC 217 · Contains Duplicate (Easy)

**Pattern:** hash set (existence check)

**Key logic:** maintain a `seen` set while scanning `nums`. If `x in seen`, return `True` immediately; otherwise add `x` to `seen`.

**Complexity:** O(n) time, O(n) space. Sorting adjacent comparison is O(n log n) time, O(1) extra space.

**Pitfalls / follow-ups:**
- Empty or single-element arrays (`len(nums) <= 1`) always return `False`.
- If O(n) auxiliary space is disallowed, sort `nums` in-place and check `nums[i] == nums[i + 1]`.

---

**Code + tests:** [`0217_contains_duplicate.py`](0217_contains_duplicate.py)

---

## LC 242 · Valid Anagram (Easy)

**Pattern:** hash map / fixed-size frequency array

**Key logic:** check `len(s) == len(t)` first, then count character frequencies in `s` and subtract character frequencies in `t` (using `Counter(s) == Counter(t)` or a 26-slot array). Any non-zero count means not an anagram.

**Complexity:** O(n) time, O(1) space for lowercase a–z (O(k) space for Unicode character sets). Sorting both strings is O(n log n).

**Pitfalls / follow-ups:**
- Early exit on `len(s) != len(t)` avoids unnecessary work.
- Follow-up ("Unicode inputs?"): use `collections.Counter` / `dict` instead of a fixed 26-element list.

---

**Code + tests:** [`0242_valid_anagram.py`](0242_valid_anagram.py)

---

## LC 347 · Top K Frequent Elements (Medium)

**Pattern:** counting + bucket sort (or heap)

**Key logic:** count frequencies first. A frequency is at most `n`, so use an array of buckets where `bucket[f]` holds the numbers that appear `f` times. Walk the buckets from high to low until k numbers are collected. This avoids sorting.

**Complexity:**
- Bucket sort: O(n) time, O(n) space.
- Heap alternative: `heapq.nlargest(k, cnt.keys(), key=cnt.get)` is O(n log k).
- Full sort: O(n log n).

**Follow-up:** "better than O(n log n)?" Answer with buckets (O(n)) or a size-k heap (O(n log k)).

---

**Code + tests:** [`0347_top_k_frequent_elements.py`](0347_top_k_frequent_elements.py)

---

## LC 819 · Most Common Word (Easy)

**Pattern:** hash set + hash map (normalization + frequency count)

**Key logic:** convert `banned` to `banned_set` for O(1) membership checks. Lowercase `paragraph` and extract contiguous `[a-z]+` tokens with `re.findall(r"[a-z]+", paragraph.lower())` so adjacent punctuation splits cleanly. Count non-banned words with `Counter` and return `counts.most_common(1)[0][0]`.

**Complexity:** O(n + m) time, O(n + m) space (`n = len(paragraph)`, `m = total chars in banned`).

**Pitfalls / follow-ups:**
- Plain `.split()` fails on inputs like `"b,b,b,c"` where commas have no spaces; `re.findall(r"[a-z]+", ...)` (or replacing non-letters with spaces before `.split()`) handles it cleanly.
- Convert `banned` to a `set` *before* filtering words so each lookup is O(1).

---

**Code + tests:** [`0819_most_common_word.py`](0819_most_common_word.py)