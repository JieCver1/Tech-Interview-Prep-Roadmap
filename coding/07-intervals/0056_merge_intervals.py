"""
LC 56 · Merge Intervals · Medium
https://leetcode.com/problems/merge-intervals/

Pattern:    sort by start, then sweep
Complexity: O(n log n) time (from the sort), O(n) output space.
"""

def merge(intervals):
    intervals.sort(key=lambda x: x[0])
    res = []
    for s, e in intervals:
        if res and s <= res[-1][1]:
            res[-1][1] = max(res[-1][1], e)
        else:
            res.append([s, e])
    return res


def test_merge_intervals():
    assert merge([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]]
    assert merge([[1,4],[0,4]]) == [[0,4]]
