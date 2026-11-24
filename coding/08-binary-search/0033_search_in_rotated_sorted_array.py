"""
LC 33 · Search in Rotated Sorted Array · Medium
https://leetcode.com/problems/search-in-rotated-sorted-array/

Pattern:    modified binary search
Complexity: O(log n) time, O(1) space.
"""

def search(nums, target):
    l, r = 0, len(nums) - 1
    while l <= r:
        m = (l + r) // 2
        if nums[m] == target:
            return m
        if nums[l] <= nums[m]:  # left half sorted
            if nums[l] <= target < nums[m]:
                r = m - 1
            else:
                l = m + 1
        else:                   # right half sorted
            if nums[m] < target <= nums[r]:
                l = m + 1
            else:
                r = m - 1
    return -1


def test_search_in_rotated_sorted_array():
    for nums, t, ans in [([4,5,6,7,0,1,2],0,4), ([4,5,6,7,0,1,2],3,-1), ([1],0,-1), ([3,1],1,1), ([5,1,3],5,0)]:
        assert search(nums, t) == ans, (nums, t)
