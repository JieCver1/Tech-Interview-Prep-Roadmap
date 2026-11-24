"""
LC 215 · Kth Largest Element in an Array · Medium
https://leetcode.com/problems/kth-largest-element-in-an-array/

Pattern:    heap of size k, or quickselect
Complexity: - Heap: O(n log k) time, O(k) space.
- Quickselect: O(n) average, O(n²) worst case (made unlikely by a random pivot).
"""
import heapq, random


def findKthLargest(nums, k):
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


def findKthLargestQS(nums, k):
    pivot = random.choice(nums)
    big = [x for x in nums if x > pivot]
    eq = [x for x in nums if x == pivot]
    small = [x for x in nums if x < pivot]
    if k <= len(big):
        return findKthLargestQS(big, k)
    if k <= len(big) + len(eq):
        return pivot
    return findKthLargestQS(small, k - len(big) - len(eq))


def test_kth_largest_element_in_an_array():
    for f in (findKthLargest, findKthLargestQS):
        assert f([3,2,1,5,6,4], 2) == 5
        assert f([3,2,3,1,2,4,5,5,6], 4) == 4
