"""
LC 1 · Two Sum · Easy
https://leetcode.com/problems/two-sum/

Pattern:    hash map (complement lookup)
Complexity: O(n) time, O(n) space. Brute force is O(n²).
"""

def twoSum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i


def test_two_sum():
    assert twoSum([2,7,11,15], 9) == [0,1]
    assert twoSum([3,3], 6) == [0,1]
