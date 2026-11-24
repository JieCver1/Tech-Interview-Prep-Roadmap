# 12 · Design Classes

**When to use:** "implement a class with O(1) operations"

**Picture:** Combine data structures: each one gives you one O(1) operation.

**Template:**
```python
class LRUCache:
    def __init__(self, cap):
        self.cap, self.d = cap, OrderedDict()
    def get(self, k): ...
    def put(self, k, v): ...
```

[All patterns](README.md) · [Repo home](../README.md)

**Problems:**
- [ ] LC 146. LRU Cache — explained below
- [ ] LC 380. Insert Delete GetRandom O — explained below
- [ ] LC 1396. Design Underground System — explained below
- [ ] LC 981 Time Based Key-Value Store

**Common mistakes:**
- Not storing the key in the node (LRU eviction needs it)
- RandomizedSet: update the moved element's index before deleting

---

### 146. LRU Cache (Medium), a very common interview question

**Pattern:** hash map + doubly linked list

**Key logic:** two O(1) requirements:
- find a key → a **hash map** `key → node`
- move a node to the front, or evict the least-recent one → a **doubly linked list** (O(1) unlink when you hold the node).

Use sentinel `head`/`tail` nodes so there are no null checks. `head.next` is the least recent and `tail.prev` the most recent. `get` moves the node to MRU. `put` inserts or updates at MRU, and evicts `head.next` if over capacity.

**Complexity:** O(1) per operation, O(capacity) space.

**Interview tip:** mention `OrderedDict` (Python) or `LinkedHashMap` (Java), but expect to be asked to **build the manual version**. Store the key inside the node, because eviction needs it to delete from the map.

```python
class LRUCache:
    def __init__(self, capacity):
        self.cap, self.d = capacity, OrderedDict()
    def get(self, key):
        if key not in self.d:
            return -1
        self.d.move_to_end(key)
        return self.d[key]
    def put(self, key, value):
        self.d[key] = value
        self.d.move_to_end(key)
        if len(self.d) > self.cap:
            self.d.popitem(last=False)
```

Manual version (the one to practise):

```python
class DNode:
    def __init__(self, k=0, v=0):
        self.k, self.v, self.prev, self.next = k, v, None, None

class LRUCacheManual:
    def __init__(self, capacity):
        self.cap, self.map = capacity, {}
        self.head, self.tail = DNode(), DNode()  # head.next = LRU, tail.prev = MRU
        self.head.next, self.tail.prev = self.tail, self.head
    def _remove(self, n):
        n.prev.next, n.next.prev = n.next, n.prev
    def _add(self, n):  # insert before tail (most recent)
        n.prev, n.next = self.tail.prev, self.tail
        self.tail.prev.next = n
        self.tail.prev = n
    def get(self, key):
        if key not in self.map:
            return -1
        n = self.map[key]
        self._remove(n); self._add(n)
        return n.v
    def put(self, key, value):
        if key in self.map:
            self._remove(self.map[key])
        n = self.map[key] = DNode(key, value)
        self._add(n)
        if len(self.map) > self.cap:
            lru = self.head.next
            self._remove(lru)
            del self.map[lru.k]
```

---

### 380. Insert Delete GetRandom O(1) (Medium)

**Pattern:** array + hash map (value → index)

**Key logic:** `getRandom` in O(1) needs an **array** (random index). O(1) membership needs a **map**. Deleting from the middle of an array is O(n), so the trick is to **swap the target with the last element, then pop the end**, and update the moved element's index in the map.

**Complexity:** O(1) average per operation, O(n) space.

**Pitfalls:** update `idx[last]` *before* deleting `idx[val]`. The order also handles removing the last element itself.

```python
class RandomizedSet:
    def __init__(self):
        self.idx, self.vals = {}, []
    def insert(self, val):
        if val in self.idx:
            return False
        self.idx[val] = len(self.vals)
        self.vals.append(val)
        return True
    def remove(self, val):
        if val not in self.idx:
            return False
        i, last = self.idx[val], self.vals[-1]
        self.vals[i], self.idx[last] = last, i  # move last into the hole
        self.vals.pop()
        del self.idx[val]
        return True
    def getRandom(self):
        return random.choice(self.vals)
```

---

### 1396. Design Underground System (Medium)

**Pattern:** design with two hash maps

**Key logic:**
- `checkins: id → (station, time)` holds open trips.
- `stats: (start, end) → [total_time, count]` holds aggregates.

On check-out, pop the open trip and add its duration to the route's stats. The average is `total / count`, O(1). Store aggregates, not lists of trips.

**Complexity:** O(1) per operation. Space is O(active riders + routes).

**Follow-ups:** a running sum could overflow (in Java use `long` or `double`). The tuple key `(start, end)` is directional, so A→B ≠ B→A.

```python
class UndergroundSystem:
    def __init__(self):
        self.checkins = {}                     # id -> (station, t)
        self.stats = defaultdict(lambda: [0, 0])  # (start, end) -> [total, count]
    def checkIn(self, id, stationName, t):
        self.checkins[id] = (stationName, t)
    def checkOut(self, id, stationName, t):
        start, t0 = self.checkins.pop(id)
        st = self.stats[(start, stationName)]
        st[0] += t - t0
        st[1] += 1
    def getAverageTime(self, startStation, endStation):
        total, cnt = self.stats[(startStation, endStation)]
        return total / cnt
```
