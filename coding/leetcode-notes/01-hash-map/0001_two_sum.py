"""
LC 1 - Two Sum - Easy
https://leetcode.com/problems/two-sum/

Pattern:    hash map (complement lookup)
Complexity: O(n) time, O(n) space

Hints:
1. Brute force checks every pair in O(n²). How do you avoid scanning the rest of the array?
2. For each `num`, the exact partner needed is `residual = target - num`.
3. Store seen numbers (`value -> index`) as you iterate, and check before inserting.

Key logic:
For each `num`, compute `residual = target - num` and check in O(1) if it is already in
`seen` (`value -> original index`). Checking *before* inserting guarantees an element
never pairs with itself.

Pitfalls / follow-ups:
- Check-then-insert order handles duplicate values like `[3, 3], target = 6`.
- If the input array is sorted, use Two Pointers instead for O(1) space (LC 167).
- If asked for all pairs or total count of pairs, store frequencies instead of indices.
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # idea: array of nums and the target is the result, only one solution
        # need to return the index of the two numbers that can return sum equals to
        # target.
        # Hashmap: value -> original index
        seen = {}  
        # idx: index, num = number
        # use enumerate to pair index with num
        for idx, num in enumerate(nums):
            residual = target - num
            # check if complement was already seen
            if residual in seen:
                return [seen[residual], idx]
            seen[num] = idx
        return []


def test_two_sum():
    sol = Solution()
    assert sol.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert sol.twoSum([3, 2, 4], 6) == [1, 2]
    assert sol.twoSum([3, 3], 6) == [0, 1]