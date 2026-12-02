# Python for LeetCode — Cheat Sheet

Keep it open while practising.

## Imports (put at the top)

```python
import re
from collections import Counter, defaultdict, deque, OrderedDict
import heapq, bisect, math
from functools import lru_cache   # or @cache
from itertools import accumulate, combinations, permutations, product
```

## Re (Regular Expressions)

```python
import re
re.findall(r"[a-z]+", s.lower())     # extract all lowercase words, ignoring punctuation
p = re.compile(r"^(?:...){3}...$")   # pre-compile pattern for repeated reuse
p.fullmatch(s)                       # match ENTIRE string (prevents trailing \n or junk)
re.sub(r"[^a-z0-9]", "", s.lower())  # strip everything except lowercase alphanumeric
# Non-capturing group: (?:...)   Exact count: {1,4}   Escape literal dot: \.
```

## String (immutable!)

```python
len(s); s[i]; s[-1]; s[a:b]; 
s[::-1] # reverse
s.split()         # split on whitespace → list
s.split(",")      # split on separator
"".join(lst)      # list of str → str
"-".join(["a","b"])   # 'a-b'
s.strip() / lstrip() / rstrip()
s.lower(); s.upper()
s.isdigit(); s.isalpha(); s.isalnum(); s.isspace()
s.find(t)     # index or -1 (s.index raises)
s.count(t); s.replace(a, b); s.startswith(t)
ord("a") → 97 ; chr(98) → 'b'
ord(c) - ord("a")   # letter → 0..25
"".join(sorted(s))  # sorted letters → anagram key
f"{x}:{y:.2f}"      # format
```

```python
# building a string in a loop: use a list, join once
parts = []; parts.append(c); res = "".join(parts)
```

## List

```python
a = [] # initialize the list or just []

a = [0] * n                    # 1D
g = [[0] * C for _ in range(R)]  # 2D (NOT [[0]*C]*R !)
a.append(x); a.pop(); a.pop(i)  # pop() O(1), pop(0) O(n)
a.insert(i, x); a.extend(b); a.remove(x)
a.index(x); a.count(x); x in a  # O(n)
a.reverse(); a[::-1]
a.sort()                        # in place, returns None
b = sorted(a)                   # new list, any iterable
a.sort(key=lambda x: (x[0], -x[1]))  # multi-key
sorted(a, reverse=True)
min(a); max(a); sum(a)
max(a, key=len)                 # by criterion
a[-1]            # last = stack top
copy = a[:]      # shallow copy
[x*2 for x in a if x > 0]       # comprehension
```

## Loops & helpers, a is an iterable (like a list, tuple, or string)

```python
enumerate(a) # adds an automatic counter (index) to an iterable, so you get both the index and the item at the same time during a loop

for i, x in enumerate(a): ...       # index + value
for x, y in zip(a, b): ...          # pair up
for i in range(n - 1, -1, -1): ...  # backwards
for r, c in ((0,1),(1,0),(0,-1),(-1,0)): # 4 dirs
any(x > 0 for x in a); all(...)
list(accumulate(a))   # prefix sums
divmod(7, 2) → (3, 1)

tuple(a) # make an iterable hashable for dict/set keys
list(a)  # convert iterable to list
```

## Dict (hash map) — O(1) avg

```python
d = {}; d[k] = v; del d[k]
k in d                 # membership O(1)
d.get(k, 0)            # default if missing
d[k] = d.get(k, 0) + 1 # counting
d.setdefault(k, []).append(v)
d.pop(k, None)         # remove safely
for k, v in d.items(): ...
d.keys(); d.values()
sorted(d, key=d.get)   # keys by value
{x: i for i, x in enumerate(a)}  # comprehension
mapping = {")": "(", "}": "{", "]": "["} # Maps each closing bracket to its expected opening partner for O(1) lookup
```

Keys must be **hashable**: str, int, tuple ✔ · list, set, dict ✘ → use `tuple(lst)`.

## defaultdict / Counter

```python
from collections import Counter, defaultdict

g = defaultdict(list); g[u].append(v)   # graph adj / grouping
cnt = defaultdict(int); cnt[x] += 1     # manual counting

c = Counter("aab")                      # Counter({'a': 2, 'b': 1}) — O(n) build
c = Counter(w for w in words if w not in banned_set)  # count with generator filter
c["z"]                                  # 0 (missing key returns 0, never KeyError)
c.most_common(k)                        # [(elem, count), ...] top k — O(n log k)
c.most_common(1)[0][0]                  # single most frequent element
Counter(s) == Counter(t)                # anagram / multiset equality check — O(n)
c1 - c2; c1 + c2                        # multiset diff/sum (drops counts ≤ 0)
c.subtract(t)                           # subtract counts in-place (keeps 0 and negative!)
list(c.elements())                      # expand back: ['a', 'a', 'b']
c.total()                               # sum of all counts (Python 3.10+)
```

## Set — O(1) avg

```python
s = set(); s.add(x); s.remove(x)  # remove raises
s.discard(x)          # no error
x in s
a | b; a & b; a - b   # union, inter, diff
seen = set()          # visited in BFS/DFS
len(set(a)) == len(a) # all unique?
```

## Stack / Queue (deque)

```python
stack = []; stack.append(x); stack.pop(); stack[-1]
if stack: ...         # check empty before pop!
q = deque([start])
q.append(x); q.popleft()   # queue, both O(1)
q.appendleft(x); q.pop()
while q:
    for _ in range(len(q)):   # level by level
        node = q.popleft()
```

## heapq — MIN-heap only

```python
h = []; heapq.heappush(h, x); heapq.heappop(h)
h[0]                  # peek smallest
heapq.heapify(a)      # O(n), in place
heapq.heappush(h, -x) # MAX-heap: negate
heapq.heappush(h, (dist, i))   # tuples: by 1st field
heapq.nlargest(k, a); heapq.nsmallest(k, a, key=f)
# top-k largest → min-heap of size k:
heapq.heappush(h, x)
if len(h) > k: heapq.heappop(h)
```

## Binary search

```python
bisect.bisect_left(a, x)   # first idx with a[i] ≥ x
bisect.bisect_right(a, x)  # first idx with a[i] > x
bisect.insort(a, x)        # insert keeping sorted
l, r = 0, len(a) - 1
while l <= r:
    m = (l + r) // 2
    if a[m] == t: return m
    if a[m] < t: l = m + 1
    else: r = m - 1
```

## Linked list / tree templates

```python
dummy = tail = ListNode()       # build result
slow = fast = head
while fast and fast.next: slow, fast = slow.next, fast.next.next

def dfs(node):
    if not node: return 0
    return 1 + max(dfs(node.left), dfs(node.right))
```

## Numbers & misc

```python
float("inf"); float("-inf")   # init min / max
7 // 2 → 3 ; -7 // 2 → -4 (floors!) ; int(-7/2) → -3
7 % 3; abs(x); x ** 2; pow(a, b, mod)
math.sqrt(x); math.gcd(a, b); math.ceil(x)
@lru_cache(None)   # memoize recursion (DP)
def f(i, j): ...
import sys; sys.setrecursionlimit(10**6)
```

## Complexity of common ops

| Operation | Cost |
|---|---|
| list append / pop() / a[i] | O(1) |
| list pop(0) / insert(0) / x in list | O(n) |
| dict / set get, add, in, del | O(1) avg |
| deque append / popleft | O(1) |
| heappush / heappop | O(log n) |
| heapify | O(n) |
| sort / sorted | O(n log n) |
| slicing a[i:j] / s + t | O(k) copy |
| bisect | O(log n) |

## Common traps

```python
[[0]*C]*R        # ✘ rows share the same list
a = a.sort()     # ✘ a becomes None
d[k] += 1        # ✘ KeyError → use get / defaultdict
s[0] = "x"       # ✘ strings immutable
stack.pop()      # ✘ on empty → IndexError
def f(a=[]):     # ✘ mutable default shared
is vs ==         # is = same object (nodes), == = equal value
re.match(p, s)   # ✘ allows trailing chars/newlines → use re.fullmatch(p, s)
```

## Learned while practising

```python
not stack              # True if empty (same as len(stack) == 0; no isEmpty() in Python)
if not stack or stack.pop() != x:   # `or` stops early → pop() never runs on an empty stack
tail.next = a or b     # `or` returns the first non-empty value, not just True/False
count[x] = count.get(x, 0) + 1     # count safely (NOT count[x] = +1)
seen = set(); x in seen            # O(1) "have I seen it?" (a list would be O(n))
[[] for _ in range(n)]             # n independent lists (NOT [[]] * n)
sorted(d, key=d.get, reverse=True) # dict keys sorted by value, biggest first
```

---

## ✍️ My additions

> Add anything you had to look up while solving problems. Format: `code  # what it does — problem where I needed it`

```python
# Counter & canonical keys
counts = Counter(nums)                  # frequency map in O(n) — LC 347
counts = Counter(w for w in words if w not in banned_set)  # filtered count — LC 819
counts.most_common(1)[0][0]             # extract top word directly — LC 819
Counter(s) == Counter(t)                # one-liner anagram check — LC 242
counts = [0] * 26; counts[ord(c) - ord("a")] += 1; key = tuple(counts)  # O(k) anagram key — LC 49
buckets = [[] for _ in range(len(nums) + 1)]  # freq-indexed buckets (size n+1) — LC 347

# Sequence & window tricks
if (num - 1) not in num_set: ...    # start walk only at sequence heads — LC 128
if ch in last_seen and last_seen[ch] >= left: left = last_seen[ch] + 1  # jump left safely — LC 3
window_len = right - left + 1        # inclusive sliding window length — LC 3

# Two-pointer & prefix/suffix guards
while left < right and not s[left].isalnum(): left += 1  # keep left < right inside skip loop — LC 125
answer[i] = prefix; prefix *= nums[i]  # write before updating to exclude self — LC 238

# Stack & regex parsing
min_stack.append(val if not min_stack else min(val, min_stack[-1]))  # sync min per depth — LC 155
words = re.findall(r"[a-z]+", paragraph.lower())  # split words ignoring adjacent commas — LC 819
pattern_v4.fullmatch(queryIP)        # strict full-string IPv4/IPv6 check — LC 468
```