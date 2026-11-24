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

[All patterns](README.md) · [Repo home](../README.md)

**Problems:**
- [ ] LC 1. Two Sum — explained below
- [ ] LC 49. Group Anagrams — explained below
- [ ] LC 347. Top K Frequent Elements — explained below
- [ ] LC 128 Longest Consecutive Sequence

**Common mistakes:**
- Using `[]` (list) instead of `{}` (dict)
- `count[x] = +1` sets to 1; use `count.get(x, 0) + 1`
- Lists aren't hashable → use `tuple(...)` as a key

---

### 1. Two Sum (Easy)

**Pattern:** hash map (complement lookup)

**Key logic:** for each `x`, the partner we need is `target - x`. Instead of searching for it (O(n)), remember every number already seen in a map `value → index`. Check *before* inserting, so an element can't pair with itself.

**Complexity:** O(n) time, O(n) space. Brute force is O(n²).

**Pitfalls / follow-ups:**
- Check-then-insert order handles `[3,3], target 6`.
- If the array is **sorted**, use two pointers for O(1) space (that's LC 167).
- If asked for all pairs or a count, the same map works but stores counts.

```python
def twoSum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
```

---

### 49. Group Anagrams (Medium)

**Pattern:** hash map with a canonical key

**Key logic:** anagrams share the same letter multiset. Turn each word into a key that is identical for all its anagrams, then group by key. Two key choices:
- `''.join(sorted(s))`: O(k log k) per word, simplest to write.
- 26-length count tuple: O(k) per word, the optimal one.

**Complexity:** O(n·k) with the count key (n words, max length k). O(n·k log k) with the sorted key. O(n·k) space.

**Pitfalls:** lists aren't hashable, so convert the count to a `tuple`. If the input is unicode rather than a–z, use the sorted key or `Counter` frozen into a tuple.

```python
def groupAnagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        count = [0] * 26
        for c in s:
            count[ord(c) - 97] += 1
        groups[tuple(count)].append(s)
    return list(groups.values())
```

---

### 347. Top K Frequent Elements (Medium)

**Pattern:** counting + bucket sort (or heap)

**Key logic:** count frequencies first. A frequency is at most `n`, so use an array of buckets where `bucket[f]` holds the numbers that appear `f` times. Walk the buckets from high to low until k numbers are collected. This avoids sorting.

**Complexity:**
- Bucket sort: O(n) time, O(n) space.
- Heap alternative: `heapq.nlargest(k, cnt.keys(), key=cnt.get)` is O(n log k).
- Full sort: O(n log n).

**Follow-up:** "better than O(n log n)?" Answer with buckets (O(n)) or a size-k heap (O(n log k)).

```python
def topKFrequent(nums, k):
    buckets = [[] for _ in range(len(nums) + 1)]
    for x, f in Counter(nums).items():
        buckets[f].append(x)
    res = []
    for f in range(len(buckets) - 1, 0, -1):
        for x in buckets[f]:
            res.append(x)
            if len(res) == k:
                return res
```
