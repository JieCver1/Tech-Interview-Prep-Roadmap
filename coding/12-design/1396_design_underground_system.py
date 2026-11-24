"""
LC 1396 · Design Underground System · Medium
https://leetcode.com/problems/design-underground-system/

Pattern:    design with two hash maps
Complexity: O(1) per operation. Space is O(active riders + routes).
"""
from collections import defaultdict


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


def test_design_underground_system():
    u = UndergroundSystem()
    u.checkIn(45, "Leyton", 3); u.checkIn(32, "Paradise", 8); u.checkIn(27, "Leyton", 10)
    u.checkOut(45, "Waterloo", 15); u.checkOut(27, "Waterloo", 20); u.checkOut(32, "Cambridge", 22)
    assert u.getAverageTime("Paradise", "Cambridge") == 14
    assert u.getAverageTime("Leyton", "Waterloo") == 11
