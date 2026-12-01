"""
LC 347 - Top K Frequent Elements - Medium
https://leetcode.com/problems/top-k-frequent-elements/

Pattern:    hash map (frequency counting) + bucket sort
Complexity: O(n) time, O(n) space

Problem:
Given an integer array `nums` and an integer `k`, return the `k` most frequent elements.
You may return the answer in any order. Follow-up: time complexity must be better than O(n log n).

Hints:
1. Counting frequencies takes O(n) with `Counter(nums)`. Sorting all unique pairs takes O(n log n).
2. Notice that the maximum possible frequency of any element is `len(nums)`.
3. Use an array of `len(nums) + 1` buckets where `buckets[freq]` holds all numbers appearing `freq` times, then scan from highest index down.

Key logic:
- Optimal (Counting + Bucket Sort): Count frequencies in O(n), place each number into `buckets[freq]`,
  and walk backward from `len(buckets) - 1` down to `1`, collecting numbers until `len(result) == k`
  (O(n) time, O(n) space).
- Heap alternative: `heapq.nlargest(k, counts.keys(), key=counts.get)` runs in O(n log k) time.

Pitfalls / follow-ups:
- `buckets` must have size `len(nums) + 1` (indices `0..n`) so when all `n` elements are identical
  (e.g., `[1]`, `k = 1`), `buckets[n]` does not raise an `IndexError`.
- Always create buckets with `[[] for _ in range(len(nums) + 1)]`, never `[[]] * (len(nums) + 1)`
  (which shares the same inner list reference across all indices).
- Follow-up ("Better than O(n log n)?"): Bucket sort achieves O(n) time; a min-heap of size `k` achieves O(n log k).
"""

from collections import Counter


class Solution:
    # Optimal (Counting + Bucket Sort): O(n) time, O(n) space
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # 1. Count how many times each number appears: O(n)
        counts = Counter(nums)
        
        # 2. Index = frequency, Value = list of numbers with that frequency
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in counts.items():
            buckets[freq].append(num)
            
        # 3. Walk backward from highest frequency to collect k elements
        result = []
        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                result.append(num)
                if len(result) == k:
                    return result


def test_top_k_frequent_elements():
    sol = Solution()
    assert sorted(sol.topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert sol.topKFrequent([1], 1) == [1]
    assert sorted(sol.topKFrequent([4, 1, -1, 2, -1, 2, 3], 2)) == [-1, 2]