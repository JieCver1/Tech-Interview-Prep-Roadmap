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

[All patterns](../README.md)

**Problems:**
- [ ] [LC 146 · LRU Cache](0146_lru_cache.py)
- [ ] [LC 380 · Insert Delete GetRandom O](0380_insert_delete_getrandom_o1.py)
- [ ] [LC 1396 · Design Underground System](1396_design_underground_system.py)
- [ ] LC 981 · Time Based Key-Value Store _(practice, no solution yet)_

**Common mistakes:**
- Not storing the key in the node (LRU eviction needs it)
- RandomizedSet: update the moved element's index before deleting

---

## LC 146 · LRU Cache (Medium)

**Pattern:** hash map + doubly linked list

**Key logic:** two O(1) requirements:
- find a key → a **hash map** `key → node`
- move a node to the front, or evict the least-recent one → a **doubly linked list** (O(1) unlink when you hold the node).

Use sentinel `head`/`tail` nodes so there are no null checks. `head.next` is the least recent and `tail.prev` the most recent. `get` moves the node to MRU. `put` inserts or updates at MRU, and evicts `head.next` if over capacity.

**Complexity:** O(1) per operation, O(capacity) space.

**Interview tip:** mention `OrderedDict` (Python) or `LinkedHashMap` (Java), but expect to be asked to **build the manual version**. Store the key inside the node, because eviction needs it to delete from the map.

Manual version (the one to practise):

---

**Code + tests:** [`0146_lru_cache.py`](0146_lru_cache.py)

---

## LC 380 · Insert Delete GetRandom O(1) (Medium)

**Pattern:** array + hash map (value → index)

**Key logic:** `getRandom` in O(1) needs an **array** (random index). O(1) membership needs a **map**. Deleting from the middle of an array is O(n), so the trick is to **swap the target with the last element, then pop the end**, and update the moved element's index in the map.

**Complexity:** O(1) average per operation, O(n) space.

**Pitfalls:** update `idx[last]` *before* deleting `idx[val]`. The order also handles removing the last element itself.

---

**Code + tests:** [`0380_insert_delete_getrandom_o1.py`](0380_insert_delete_getrandom_o1.py)

---

## LC 1396 · Design Underground System (Medium)

**Pattern:** design with two hash maps

**Key logic:**
- `checkins: id → (station, time)` holds open trips.
- `stats: (start, end) → [total_time, count]` holds aggregates.

On check-out, pop the open trip and add its duration to the route's stats. The average is `total / count`, O(1). Store aggregates, not lists of trips.

**Complexity:** O(1) per operation. Space is O(active riders + routes).

**Follow-ups:** a running sum could overflow (in Java use `long` or `double`). The tuple key `(start, end)` is directional, so A→B ≠ B→A.

---

**Code + tests:** [`1396_design_underground_system.py`](1396_design_underground_system.py)
