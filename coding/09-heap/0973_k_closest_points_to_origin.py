"""
LC 973 · K Closest Points to Origin · Medium
https://leetcode.com/problems/k-closest-points-to-origin/

Pattern:    max-heap of size k (the mirror image of 215)
Complexity: O(n log k) time, O(k) space. Quickselect gives O(n) average.
"""
import heapq


def kClosest(points, k):
    heap = []
    for x, y in points:
        heapq.heappush(heap, (-(x*x + y*y), x, y))
        if len(heap) > k:
            heapq.heappop(heap)
    return [[x, y] for _, x, y in heap]


def test_k_closest_points_to_origin():
    assert kClosest([[1,3],[-2,2]], 1) == [[-2,2]]
    assert sorted(kClosest([[3,3],[5,-1],[-2,4]], 2)) == sorted([[3,3],[-2,4]])
