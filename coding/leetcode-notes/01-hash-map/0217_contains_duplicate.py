"""
LC 217 - Contains Duplicate - Easy
https://leetcode.com/problems/contains-duplicate/

Pattern:    hash set (existence check) / sorting
Complexity: O(n) time, O(n) space (optimal) | O(n log n) time, O(1) space (original)

Problem:
Given an integer array `nums`, return `true` if any value appears at least twice in the
array, and return `false` if every element is distinct.

Hints:
1. Sorting puts duplicate elements next to each other in O(n log n) time without extra memory.
2. To drop the runtime from O(n log n) down to O(n), trade O(n) space for O(1) lookups.
3. Track every number seen so far in a `set` and exit early on a match.

Key logic:
- Optimal (Hash Set): Maintain a `seen` set while scanning `nums`. If `x` is already in
  `seen`, return `True` immediately; otherwise add `x` to `seen` (O(n) time, O(n) space).
- Original version (Sorting): Sort `nums` in-place so duplicate values become adjacent,
  then check if `nums[i] == nums[i + 1]` (O(n log n) time, O(1) extra space).

Pitfalls / follow-ups:
- `nums.sort()` mutates the input list in-place (pass fresh lists when running multiple
  implementations in tests).
- Empty or single-element lists (`len(nums) <= 1`) always return `False`.
- Follow-up ("O(1) extra space?"): Sorting in-place and checking adjacent elements is the
  optimal approach when O(n) auxiliary memory is not allowed.
"""


class Solution:
    # 1. Optimal (Hash Set): O(n) time, O(n) space
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for x in nums:
            if x in seen:
                return True
            seen.add(x)
        return False

    # 2. Original version (Sorting): O(n log n) time, O(1) extra space
    def containsDuplicate_original(self, nums: list[int]) -> bool:
        #idea: if any value exist twice then return true
        #case of only one element
        if len(nums) <= 1:
            return False
        
        nums.sort()
        for i in range(len(nums)-1):
            if nums[i] == nums[i+1]:
                return True
            
        return False


def test_contains_duplicate():
    sol = Solution()
    for fn in (sol.containsDuplicate, sol.containsDuplicate_original):
        assert fn([1, 2, 3, 1]) is True
        assert fn([1, 2, 3, 4]) is False
        assert fn([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True
        assert fn([1]) is False
        assert fn([]) is False