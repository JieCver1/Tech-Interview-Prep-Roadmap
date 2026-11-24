"""Design — tested Python solutions. Run tests with: python -m pytest tests/"""
import heapq, random
from collections import defaultdict, Counter, deque, OrderedDict
from solutions.structures import ListNode, TreeNode, Node

# LC 146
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


# LC 146 (manual)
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


# LC 1396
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


# LC 380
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
