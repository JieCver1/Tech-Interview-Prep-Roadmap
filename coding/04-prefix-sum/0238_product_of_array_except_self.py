"""
LC 238 · Product of Array Except Self · Medium
https://leetcode.com/problems/product-of-array-except-self/

Pattern:    prefix / suffix products
Complexity: O(n) time, O(1) extra space (the output array doesn't count).
"""

def productExceptSelf(nums):
    n = len(nums)
    res = [1] * n
    pre = 1
    for i in range(n):
        res[i] = pre
        pre *= nums[i]
    suf = 1
    for i in range(n - 1, -1, -1):
        res[i] *= suf
        suf *= nums[i]
    return res


def test_product_of_array_except_self():
    assert productExceptSelf([1,2,3,4]) == [24,12,8,6]
    assert productExceptSelf([-1,1,0,-3,3]) == [0,0,9,0,0]
