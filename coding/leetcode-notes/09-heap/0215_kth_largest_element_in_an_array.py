"""
LC 215 · Kth Largest Element in an Array · Medium
https://leetcode.com/problems/kth-largest-element-in-an-array/

Pattern:    heap of size k, or quickselect
Complexity: - Heap: O(n log k) time, O(k) space.
- Quickselect: O(n) average, O(n²) worst case (made unlikely by a random pivot).
"""

