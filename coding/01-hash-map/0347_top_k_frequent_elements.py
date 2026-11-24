"""
LC 347 · Top K Frequent Elements · Medium
https://leetcode.com/problems/top-k-frequent-elements/

Pattern:    counting + bucket sort (or heap)
Complexity: - Bucket sort: O(n) time, O(n) space.
- Heap alternative: `heapq.nlargest(k, cnt.keys(), key=cnt.get)` is O(n log k).
- Full sort: O(n log n).
"""
from collections import Counter


def topKFrequent(nums, k):
    buckets = [[] for _ in range(len(nums) + 1)]
    for x, f in Counter(nums).items():
        buckets[f].append(x)
    res = []
    for f in range(len(buckets) - 1, 0, -1):
        for x in buckets[f]:
            res.append(x)
            if len(res) == k:
                return res


def test_top_k_frequent_elements():
    assert sorted(topKFrequent([1,1,1,2,2,3], 2)) == [1,2]
    assert topKFrequent([1], 1) == [1]
