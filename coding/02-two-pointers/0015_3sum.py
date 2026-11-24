"""
LC 15 · 3Sum · Medium
https://leetcode.com/problems/3sum/

Pattern:    sort + two pointers
Complexity: O(n²) time. Space is O(1) apart from the sort (Python's sort uses O(n)).
"""

def threeSum(nums):
    nums.sort()
    res = []
    for i in range(len(nums) - 2):
        if nums[i] > 0:
            break
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        l, r = i + 1, len(nums) - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if s < 0:
                l += 1
            elif s > 0:
                r -= 1
            else:
                res.append([nums[i], nums[l], nums[r]])
                l += 1
                while l < r and nums[l] == nums[l - 1]:
                    l += 1
                r -= 1
    return res


def test_3sum():
    assert threeSum([-1,0,1,2,-1,-4]) == [[-1,-1,2],[-1,0,1]]
    assert threeSum([0,0,0,0]) == [[0,0,0]]
    assert threeSum([0,1,1]) == []
