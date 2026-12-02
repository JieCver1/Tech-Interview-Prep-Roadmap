"""
LC 238 - Product of Array Except Self - Medium
https://leetcode.com/problems/product-of-array-except-self/

Pattern:    prefix & suffix products
Complexity: O(n) time, O(1) extra space (excluding the output array)

Problem:
Given an integer array `nums`, return an array `answer` such that `answer[i]` is equal to
the product of all the elements of `nums` except `nums[i]`. Must run in O(n) time without
using the division operation.

Hints:
1. Division (`total_product // nums[i]`) is forbidden and breaks when `nums` contains zeros.
2. Every `answer[i]` is the product of two parts: `(product of all elements left of i) * (product of all elements right of i)`.
3. Store prefix products directly inside `answer` on a forward pass, then multiply by a running `suffix` variable on a backward pass for O(1) extra space.

Key logic:
- Optimal (Prefix + Suffix Two-Pass): Initialize `answer = [1] * n`. In Pass 1 (left to right),
  write the running `prefix` product into `answer[i]` before multiplying `prefix *= nums[i]`.
  In Pass 2 (right to left), multiply `answer[i] *= suffix` before updating `suffix *= nums[i]`
  (O(n) time, O(1) auxiliary space).

Pitfalls / follow-ups:
- Update `answer[i]` *before* updating `prefix` / `suffix` so `nums[i]` itself is excluded from its own product.
- Handles zeros naturally without special-casing: one zero yields all `0`s except at the zero's index;
  two or more zeros yield all `0`s.
- Follow-up ("O(1) extra space?"): Reusing the output array `answer` to hold prefix products avoids
  allocating separate `left[]` and `right[]` arrays.
"""


class Solution:
    # Optimal (Prefix + Suffix Two-Pass): O(n) time, O(1) extra space
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        answer = [1] * n

        # Pass 1: Prefix products (product of all elements to the left of i)
        prefix = 1
        for i in range(n):
            answer[i] = prefix
            prefix *= nums[i]
            
        # Pass 2: Suffix products (multiply by all elements to the right of i)
        suffix = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= suffix
            suffix *= nums[i]
            
        return answer


def test_product_of_array_except_self():
    sol = Solution()
    assert sol.productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert sol.productExceptSelf([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    assert sol.productExceptSelf([0, 0]) == [0, 0]