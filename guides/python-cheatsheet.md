# Python for LeetCode — Cheat Sheet

Keep it open while practising.

**Contents**
1. Setup
2. Data structures: String · List · 2D grid · Tuple · Dict · defaultdict / Counter · Set · Stack / Queue · Heap
3. Built-ins & language tools: loops · sorting · numbers · bits · re · itertools · functools
4. Algorithm templates: two pointers · sliding window · prefix sum · binary search · linked list · trees · graphs · backtracking · DP · intervals · monotonic stack · trie
5. Complexity
6. Common traps
7. Pattern picker
8. My notes

---

## 1. Setup

```python
import re, math, heapq, bisect
from collections import Counter, defaultdict, deque, OrderedDict
from functools import lru_cache, cache, reduce
from itertools import accumulate, combinations, permutations, product, pairwise, groupby
from typing import List, Optional          # LeetCode signatures use these
import sys; sys.setrecursionlimit(10**6)   # deep recursion (DFS on 10^5 nodes)
```

---

## 2. Data structures

### String (immutable!)

```python
len(s); s[i]; s[-1]; s[a:b]           # slice is [a, b)
s[::-1]                                # reverse
s.split()            # split on any whitespace → list (drops empty pieces)
s.split(",")         # split on separator (keeps empty pieces)
"".join(lst)         # list of str → str
"-".join(["a", "b"]) # 'a-b'
s.strip(); s.lstrip(); s.rstrip()      # also strip("chars")
s.lower(); s.upper()
s.isdigit(); s.isalpha(); s.isalnum(); s.isspace()
s.find(t)            # index or -1   (s.index(t) raises ValueError)
s.count(t); s.replace(a, b); s.startswith(t); s.endswith(t)
ord("a") → 97 ; chr(98) → 'b'
ord(c) - ord("a")    # letter → 0..25
"".join(sorted(s))   # sorted letters → anagram key
f"{x}:{y:.2f}"       # format;  f"{n:b}" binary, f"{n:05d}" zero-pad
int("101", 2) → 5 ; bin(5) → '0b101' ; str(42) ; int("42")
```

```python
# Build strings with a list, join once (s += c in a loop can be O(n²))
parts = []
parts.append(c)
res = "".join(parts)

# Need to mutate? convert to list
chars = list(s); chars[0] = "x"; s = "".join(chars)
```

### List

```python
a = []                         # empty
a = [0] * n                    # 1D of size n
a.append(x); a.pop(); a.pop(i) # pop() O(1), pop(0) O(n)
a.insert(i, x); a.extend(b); a.remove(x)   # remove first x, raises if missing
a.index(x); a.count(x); x in a # all O(n)
a.reverse(); a[::-1]           # in place / new copy
a.sort()                       # in place, returns None
b = sorted(a)                  # new list, any iterable
min(a); max(a); sum(a)
max(a, key=len)                # by criterion
a[-1]                          # last = stack top
copy = a[:]                    # shallow copy (also a.copy(), list(a))
[x * 2 for x in a if x > 0]    # comprehension
a[i], a[j] = a[j], a[i]        # swap
```

### 2D list / grid / matrix

```python
grid = [
    [1, 2, 3],   # row 0
    [4, 5, 6],   # row 1
    [7, 8, 9],   # row 2
]
R, C = len(grid), len(grid[0])   # rows, cols
grid[1][2]          # 6 → grid[row][col]
grid[0]             # first row [1, 2, 3]
grid[-1][-1]        # 9
[row[c] for row in grid]          # column c
list(zip(*grid))                  # transpose (tuples)

g = [[0] * C for _ in range(R)]   # ✔ create R×C  (NOT [[0]*C]*R)

# Bounds check + 4 directions
DIRS = ((0, 1), (1, 0), (0, -1), (-1, 0))
for dr, dc in DIRS:
    nr, nc = r + dr, c + dc
    if 0 <= nr < R and 0 <= nc < C: ...

# Unpacking rows
intervals = [[1, 3], [2, 6], [8, 10]]
for start, end in intervals: ...
for idx, (start, end) in enumerate(intervals): ...
```

```python
# Copies
b = a[:]                     # ✘ shallow: inner lists shared → b[0][0] = 9 changes a
b = [row[:] for row in a]    # ✔ copy each row (2D only)
import copy; 
b = copy.deepcopy(a)   # ✔ any depth
```

```python
# Rotations (n × n, in place)
# 90° clockwise      = transpose + reverse each row
# 90° anti-clockwise = reverse each row + transpose
# 180°               = reverse each row + reverse row order
n = len(matrix)
for i in range(n):                       # transpose
    for j in range(i + 1, n):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
for row in matrix:                       # reverse each row
    row.reverse()
```

### Tuple

```python
t = (1, 2); t = (1,)    # single-item tuple needs the comma
a, b = t                # unpack
tuple(lst)              # make a list hashable (dict / set key)
(1, 2) < (1, 3)         # compared element by element → handy for heaps & sorting
```

### Dict (hash map) — O(1) avg

```python
d = {}; d[k] = v; del d[k]
k in d                     # membership O(1)
d.get(k, 0)                # default if missing
d[k] = d.get(k, 0) + 1     # counting
d.setdefault(k, []).append(v)
d.pop(k, None)             # remove safely
for k, v in d.items(): ...
d.keys(); d.values()
sorted(d, key=d.get)       # keys by value (ascending)
{x: i for i, x in enumerate(a)}   # value → index
mapping = {")": "(", "}": "{", "]": "["}   # bracket pairs, O(1) lookup
# dicts keep insertion order (Python 3.7+)
```

Keys must be **hashable**: `str`, `int`, `tuple` ✔ · `list`, `set`, `dict` ✘ → use `tuple(lst)` / `frozenset(s)`.

### defaultdict / Counter / OrderedDict

```python
g = defaultdict(list); g[u].append(v)   # graph adjacency / grouping
cnt = defaultdict(int); cnt[x] += 1     # manual counting

c = Counter("aab")                      # Counter({'a': 2, 'b': 1}) — O(n)
c = Counter(w for w in words if w not in banned_set)   # count with filter
c["z"]                                  # 0 (missing key → 0, no KeyError)
c.most_common(k)                        # [(elem, count), ...] top k
c.most_common(1)[0][0]                  # single most frequent element
Counter(s) == Counter(t)                # anagram / multiset equality — O(n)
c1 - c2; c1 + c2; c1 & c2; c1 | c2      # diff / sum / min / max (drop counts ≤ 0)
c.subtract(t)                           # in place, keeps 0 and negatives!
list(c.elements())                      # ['a', 'a', 'b']
c.total()                               # sum of counts (3.10+)

od = OrderedDict()                      # LRU cache (LC 146)
od.move_to_end(k)                       # mark as most recent
od.popitem(last=False)                  # evict least recent
```

### Set — O(1) avg

```python
s = set(); s.add(x)
s.remove(x)            # raises KeyError if missing
s.discard(x)           # no error
x in s
a | b; a & b; a - b; a ^ b   # union, intersection, difference, symmetric diff
seen = set()           # visited in BFS / DFS
len(set(a)) == len(a)  # all unique?
# {} is a dict! → use set() for an empty set
```

### Stack / Queue (deque)

```python
stack = []; stack.append(x); stack.pop(); stack[-1]   # check `if stack:` first!

q = deque([start])
q.append(x); q.popleft()      # queue, both O(1)
q.appendleft(x); q.pop()      # deque both ends
q[0]; q[-1]                   # peek front / back
deque(maxlen=k)               # auto-drops oldest when full

while q:                      # BFS level by level
    for _ in range(len(q)):
        node = q.popleft()
```

### Heap (heapq) — MIN-heap only

```python
h = []; heapq.heappush(h, x); heapq.heappop(h)
h[0]                          # peek smallest, O(1)
heapq.heapify(a)              # O(n), in place
heapq.heappush(h, -x)         # MAX-heap: push negatives, negate on pop
heapq.heappush(h, (dist, i))  # tuples compare by 1st field, then 2nd...
heapq.heappushpop(h, x)       # push then pop, faster than two calls
heapq.nlargest(k, a); heapq.nsmallest(k, a, key=f)

# top-k largest → min-heap of size k, O(n log k)
for x in nums:
    heapq.heappush(h, x)
    if len(h) > k: heapq.heappop(h)
# h[0] is now the k-th largest
```

---

## 3. Built-ins & language tools

### Loops & iteration helpers (`a` is any iterable)

```python
for i, x in enumerate(a): ...        # index + value  (enumerate(a, 1) starts at 1)
for x, y in zip(a, b): ...           # pair up (stops at shortest)
for i in range(n - 1, -1, -1): ...   # backwards
for x in reversed(a): ...
for a1, a2 in pairwise(a): ...       # consecutive pairs (3.10+)
any(x > 0 for x in a); all(x > 0 for x in a)
list(accumulate(a))                  # prefix sums
divmod(7, 2) → (3, 1)
list(a); tuple(a); set(a)            # convert
```

### Sorting

```python
a.sort(key=lambda x: x[0])               # by start
a.sort(key=lambda x: (x[0], -x[1]))      # start asc, then second desc
sorted(a, reverse=True)
sorted(words, key=lambda w: (-cnt[w], w))   # freq desc, then alphabetical
# Python sort is stable: equal keys keep their original order

from functools import cmp_to_key         # custom comparator (LC 179)
a.sort(key=cmp_to_key(lambda x, y: -1 if x + y > y + x else 1))
```

### Numbers & math

```python
float("inf"); float("-inf")      # init min / max
7 // 2 → 3 ; -7 // 2 → -4 (floors!) ; int(-7 / 2) → -3 (truncates)
-7 % 3 → 2                       # result takes the sign of the divisor
abs(x); x ** 2; pow(a, b, mod)   # fast modular power
MOD = 10**9 + 7
math.sqrt(x); math.isqrt(x)      # isqrt = exact integer sqrt
math.gcd(a, b); math.lcm(a, b)
math.ceil(x); math.floor(x); math.log2(x)
(a + b - 1) // b                 # ceil(a / b) for positive ints, no floats
math.comb(n, k); math.factorial(n)
round(x, 2)                      # banker's rounding on .5!
# Python ints never overflow; "32-bit" problems need manual clamping
```

### Bit manipulation

```python
x & 1           # odd?
x >> 1; x << 1  # // 2, * 2
x & (x - 1)     # drop lowest set bit;  == 0 → power of two (x > 0)
x & -x          # lowest set bit only
x ^ x == 0; x ^ 0 == x    # XOR cancels pairs → single number (LC 136)
bin(x).count("1")         # popcount (x.bit_count() in 3.10+)
(mask >> i) & 1           # is bit i set?
mask | (1 << i)           # set bit i
mask & ~(1 << i)          # clear bit i
for mask in range(1 << n): ...   # all subsets of n items
```

### re (regular expressions)

```python
re.findall(r"[a-z]+", s.lower())     # all lowercase words, ignore punctuation
re.split(r"[,\s]+", s)               # split on several separators
re.sub(r"[^a-z0-9]", "", s.lower())  # keep only lowercase alphanumerics
p = re.compile(r"^(?:...){3}...$")   # pre-compile for reuse
p.fullmatch(s)                       # whole string must match
m = re.search(r"(\d+)", s); m.group(1)   # first match anywhere, capture group
# (?:...) non-capturing · {1,4} count range · \. literal dot · \d digit · \w word char
```

### itertools / functools

```python
combinations("abc", 2)    # ab ac bc        (order doesn't matter)
permutations("abc", 2)    # ab ac ba bc ca cb
product([0, 1], repeat=3) # all 3-bit tuples
[(k, len(list(g))) for k, g in groupby("aaabb")]   # run-length: [('a',3),('b',2)]
reduce(lambda x, y: x ^ y, nums)    # fold

@cache                    # = @lru_cache(None): memoize recursion
def f(i, j): ...
f.cache_clear()           # reset if defined outside the method
```

---

## 4. Algorithm templates

### Two pointers

```python
# Opposite ends — sorted array, palindromes, container with most water
l, r = 0, len(a) - 1
while l < r:
    if cond: l += 1
    else: r -= 1

# Same direction — remove duplicates / partition in place
w = 0
for x in a:
    if keep(x):
        a[w] = x; w += 1
```

### Sliding window

```python
# Variable size: longest window satisfying a condition
left = 0; best = 0; window = defaultdict(int)
for right, x in enumerate(s):
    window[x] += 1
    while invalid(window):           # shrink until valid
        window[s[left]] -= 1
        left += 1
    best = max(best, right - left + 1)

# Fixed size k
for i in range(len(a)):
    add(a[i])
    if i >= k: remove(a[i - k])
    if i >= k - 1: record()
```

### Prefix sum

```python
pre = [0] * (n + 1)
for i, x in enumerate(a): pre[i + 1] = pre[i] + x
sum_ij = pre[j + 1] - pre[i]        # sum of a[i..j] inclusive

# Count subarrays with sum k (LC 560)
seen = defaultdict(int); seen[0] = 1; cur = ans = 0
for x in a:
    cur += x
    ans += seen[cur - k]
    seen[cur] += 1
```

### Binary search

```python
bisect.bisect_left(a, x)    # first i with a[i] >= x
bisect.bisect_right(a, x)   # first i with a[i] > x
bisect.insort(a, x)         # insert keeping sorted (O(n) shift)

# Exact match
l, r = 0, len(a) - 1
while l <= r:
    m = (l + r) // 2
    if a[m] == t: return m
    if a[m] < t: l = m + 1
    else: r = m - 1

# Binary search on the answer: smallest x where ok(x) is True
l, r = lo, hi
while l < r:
    m = (l + r) // 2
    if ok(m): r = m
    else: l = m + 1
return l
```

### Linked list

```python
dummy = tail = ListNode()             # build a result list
tail.next = node; tail = tail.next
return dummy.next

slow = fast = head                    # middle / cycle detection
while fast and fast.next:
    slow, fast = slow.next, fast.next.next

prev, cur = None, head                # reverse
while cur:
    cur.next, prev, cur = prev, cur, cur.next
return prev
```

### Trees

```python
def depth(node):                      # DFS (post-order)
    if not node: return 0
    return 1 + max(depth(node.left), depth(node.right))

def inorder(node):                    # BST inorder → sorted values
    if not node: return
    inorder(node.left); out.append(node.val); inorder(node.right)

q = deque([root]) if root else deque()    # BFS level order
while q:
    level = []
    for _ in range(len(q)):
        node = q.popleft(); level.append(node.val)
        if node.left: q.append(node.left)
        if node.right: q.append(node.right)

def valid(node, lo=float("-inf"), hi=float("inf")):   # validate BST
    if not node: return True
    return lo < node.val < hi and valid(node.left, lo, node.val) and valid(node.right, node.val, hi)
```

### Graphs

```python
g = defaultdict(list)                 # build adjacency list
for u, v in edges: g[u].append(v); g[v].append(u)

# BFS shortest path (unweighted)
dist = {start: 0}; q = deque([start])
while q:
    u = q.popleft()
    for v in g[u]:
        if v not in dist:
            dist[v] = dist[u] + 1; q.append(v)

# DFS
seen = set()
def dfs(u):
    seen.add(u)
    for v in g[u]:
        if v not in seen: dfs(v)

# Topological sort (Kahn) — course schedule
indeg = [0] * n
for u, v in edges: g[u].append(v); indeg[v] += 1
q = deque(i for i in range(n) if indeg[i] == 0); order = []
while q:
    u = q.popleft(); order.append(u)
    for v in g[u]:
        indeg[v] -= 1
        if indeg[v] == 0: q.append(v)
has_cycle = len(order) < n

# Dijkstra (non-negative weights); g[u] = [(v, w), ...]
dist = {src: 0}; h = [(0, src)]
while h:
    d, u = heapq.heappop(h)
    if d > dist.get(u, float("inf")): continue   # stale entry
    for v, w in g[u]:
        nd = d + w
        if nd < dist.get(v, float("inf")):
            dist[v] = nd; heapq.heappush(h, (nd, v))

# Union-Find
parent = list(range(n))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]   # path compression
        x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra == rb: return False           # already connected → cycle
    parent[ra] = rb; return True
```

### Backtracking

```python
res = []
def bt(start, path):
    res.append(path[:])                 # copy! (subsets: record every node)
    for i in range(start, len(nums)):
        if i > start and nums[i] == nums[i - 1]: continue   # skip dups (sort first)
        path.append(nums[i])
        bt(i + 1, path)                 # i + 1: no reuse;  i: reuse allowed
        path.pop()                      # undo
bt(0, [])
```

### Dynamic programming

```python
# Top-down (memo)
@cache
def dp(i):
    if i >= n: return 0
    return max(dp(i + 1), nums[i] + dp(i + 2))   # e.g. house robber
return dp(0)

# Bottom-up 1D
dp = [0] * (n + 1)
for i in range(1, n + 1): dp[i] = ...

# 2D (LCS / edit distance)
dp = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(1, n + 1):
    for j in range(1, m + 1):
        dp[i][j] = dp[i-1][j-1] + 1 if a[i-1] == b[j-1] else max(dp[i-1][j], dp[i][j-1])

# 0/1 knapsack in 1D: iterate capacity BACKWARDS (unbounded → forwards)
for w, v in items:
    for c in range(W, w - 1, -1):
        dp[c] = max(dp[c], dp[c - w] + v)
```

### Intervals

```python
intervals.sort(key=lambda x: x[0])
merged = []
for s, e in intervals:
    if merged and s <= merged[-1][1]:
        merged[-1][1] = max(merged[-1][1], e)
    else:
        merged.append([s, e])
```

### Monotonic stack

```python
# Next greater element (LC 739 daily temperatures)
ans = [0] * n; stack = []               # indices, values decreasing
for i, x in enumerate(a):
    while stack and a[stack[-1]] < x:
        j = stack.pop(); ans[j] = i - j
    stack.append(i)
```

### Trie

```python
class Trie:
    def __init__(self): self.root = {}
    def insert(self, w):
        node = self.root
        for ch in w: node = node.setdefault(ch, {})
        node["$"] = True                # end-of-word marker
    def search(self, w, prefix=False):
        node = self.root
        for ch in w:
            if ch not in node: return False
            node = node[ch]
        return prefix or "$" in node
```

---

## 5. Complexity

| Operation | Cost |
|---|---|
| list append / pop() / a[i] / len | O(1) |
| list pop(0) / insert(0, x) / x in list / remove | O(n) |
| dict / set get, add, in, del | O(1) avg |
| deque append / appendleft / pop / popleft | O(1) |
| heappush / heappop | O(log n) |
| heapify | O(n) |
| sort / sorted | O(n log n) |
| slicing a[i:j] / s + t / a[:] copy | O(k) |
| bisect_left / bisect_right | O(log n) |
| bisect.insort | O(n) (shift) |
| Counter(a) / set(a) / "".join | O(n) |

**What fits?** (Python ≈ 10⁷ simple ops/s, so aim conservatively)

| n | Target |
|---|---|
| ≤ 10 | O(n!) · backtracking |
| ≤ 20 | O(2ⁿ) · bitmask |
| ≤ 500 | O(n³) |
| ≤ 5 000 | O(n²) |
| ≤ 10⁵–10⁶ | O(n log n) / O(n) |
| > 10⁸ | O(log n) / O(1) |

---

## 6. Common traps

```python
[[0]*C]*R            # ✘ rows share the same list → [[0]*C for _ in range(R)]
[[]] * n             # ✘ same trap → [[] for _ in range(n)]
a = a.sort()         # ✘ a becomes None
d[k] += 1            # ✘ KeyError → d.get / defaultdict / Counter
s[0] = "x"           # ✘ strings immutable
stack.pop()          # ✘ on empty → IndexError; check `if stack:`
def f(a=[]):         # ✘ mutable default shared between calls
res.append(path)     # ✘ appends a reference that later changes → path[:]
x is y vs x == y     # is = same object (nodes, None), == = equal value
re.match(p, s)       # ✘ only anchors at start → re.fullmatch(p, s)
-7 // 2              # -4, not -3 → int(a / b) to truncate toward 0
{}                   # empty DICT, not set → set()
for x in a: a.remove(x)   # ✘ never mutate a list/dict while iterating it
```

---

## 7. Pattern picker

| Clue in the problem | Try |
|---|---|
| Sorted array, pair / triple sum | Two pointers, binary search |
| Longest / shortest substring or subarray | Sliding window |
| Subarray sum equals k | Prefix sum + hash map |
| "Have I seen X?" / count / group | dict, set, Counter |
| Top k / k-th largest / streaming median | Heap |
| Matching brackets / next greater | Stack / monotonic stack |
| Shortest path, unweighted / level order | BFS |
| Shortest path, weighted | Dijkstra |
| Connected components / cycle (undirected) | Union-Find or DFS |
| Prerequisites / ordering | Topological sort |
| All combinations / permutations / subsets | Backtracking |
| "Number of ways" / min-max over choices | DP |
| Minimize the max / smallest feasible value | Binary search on the answer |
| Prefix lookup / word search | Trie |
| Overlapping ranges | Sort by start, merge |

---

## 8. My notes

> Add anything you had to look up. Format: `code  # what it does — LC number`

### Python idioms I learned

```python
not stack                          # True if empty (no isEmpty() in Python)
if not stack or stack.pop() != x:  # `or` short-circuits → pop() never runs on empty
tail.next = a or b                 # `or` returns the first truthy value
count[x] = count.get(x, 0) + 1     # count safely (NOT count[x] = +1)
seen = set(); x in seen            # O(1) "have I seen it?" (list would be O(n))
[[] for _ in range(n)]             # n independent lists (NOT [[]] * n)
sorted(d, key=d.get, reverse=True) # dict keys sorted by value, biggest first
```

### Hashing & counting

```python
counts = Counter(nums)                                     # frequency map O(n) — LC 347
buckets = [[] for _ in range(len(nums) + 1)]               # freq-indexed buckets (size n+1) — LC 347
Counter(s) == Counter(t)                                   # one-line anagram check — LC 242
counts = [0] * 26; counts[ord(c) - ord("a")] += 1; key = tuple(counts)  # O(k) anagram key — LC 49
counts = Counter(w for w in words if w not in banned_set)  # filtered count — LC 819
counts.most_common(1)[0][0]                                # top word directly — LC 819
if (num - 1) not in num_set: ...                           # start walk only at sequence heads — LC 128
```

### Two pointers & sliding window

```python
while left < right and not s[left].isalnum(): left += 1    # keep left < right inside skip loop — LC 125
if ch in last_seen and last_seen[ch] >= left: left = last_seen[ch] + 1  # jump left safely — LC 3
window_len = right - left + 1                              # inclusive window length — LC 3
```

### Prefix / suffix

```python
answer[i] = prefix; prefix *= nums[i]   # write before updating to exclude self — LC 238
```

### Stack

```python
min_stack.append(val if not min_stack else min(val, min_stack[-1]))  # sync min per depth — LC 155
```

### Regex parsing

```python
words = re.findall(r"[a-z]+", paragraph.lower())   # split words ignoring adjacent commas — LC 819
pattern_v4.fullmatch(queryIP)                       # strict full-string IPv4/IPv6 check — LC 468
```