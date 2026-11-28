"""
LC 347 · Top K Frequent Elements · Medium
https://leetcode.com/problems/top-k-frequent-elements/

Pattern:    counting + bucket sort (or heap)
Complexity: - Bucket sort: O(n) time, O(n) space.
- Heap alternative: `heapq.nlargest(k, cnt.keys(), key=cnt.get)` is O(n log k).
- Full sort: O(n log n).
"""

