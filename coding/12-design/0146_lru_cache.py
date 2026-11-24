"""
LC 146 · LRU Cache · Medium
https://leetcode.com/problems/lru-cache/

Pattern:    hash map + doubly linked list
Complexity: O(1) per operation, O(capacity) space.
"""
from collections import OrderedDict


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


def test_lru_cache():
    for C in (LRUCache, LRUCacheManual):
        c = C(2); c.put(1, 1); c.put(2, 2); assert c.get(1) == 1
        c.put(3, 3); assert c.get(2) == -1
        c.put(4, 4); assert c.get(1) == -1 and c.get(3) == 3 and c.get(4) == 4
        c = C(2); c.put(2, 1); c.put(2, 2); assert c.get(2) == 2
