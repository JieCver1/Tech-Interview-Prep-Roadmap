"""
LC 380 · Insert Delete GetRandom O(1) · Medium
https://leetcode.com/problems/insert-delete-getrandom-o1/

Pattern:    array + hash map (value → index)
Complexity: O(1) average per operation, O(n) space.
"""
import random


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


def test_insert_delete_getrandom_o1():
    rs = RandomizedSet()
    assert rs.insert(1) and not rs.remove(2) and rs.insert(2) and rs.getRandom() in (1, 2)
    assert rs.remove(1) and not rs.insert(2) and rs.getRandom() == 2
