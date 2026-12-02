"""
LC 128 - Longest Consecutive Sequence - Medium
https://leetcode.com/problems/longest-consecutive-sequence/

Pattern:    hash set (sequence start detection) / sorting
Complexity: O(n) time, O(n) space (optimal) | O(n log n) time, O(1) space (sorting)

Problem:
Given an unsorted array of integers `nums`, return the length of the longest consecutive
elements sequence. Must run in O(n) time.

Hints:
1. Sorting puts consecutive elements in order in O(n log n), which violates the O(n) constraint.
2. Convert `nums` into a `set` for O(1) membership checks.
3. Only start counting upward (`current_num + 1`) when `num - 1` is NOT in the set (sequence start).

Key logic:
- Optimal (Hash Set Sequence Start): Convert `nums` to `num_set`. Iterate through `num_set` and
  only expand forward (`while (current_num + 1) in num_set`) when `(num - 1) not in num_set`.
  Each number is visited at most twice (once in the outer loop, once in the inner `while`),
  giving O(n) total time and O(n) space.
- Original draft (Sorting): Sort `nums` and scan adjacent distinct values, incrementing the
  streak when `nums[i + 1] == nums[i] + 1` and resetting to `1` when a gap occurs (O(n log n) time).

Pitfalls / follow-ups:
- Iterate over `num_set` rather than `nums` so duplicate values don't trigger redundant inner walks.
- Empty list `[]` must return `0`; single-element list `[x]` must return `1`.
- Early sorting draft bug: initializing `MAX = 0` fails on single-element inputs like `[0]` (returns `0`
  instead of `1`), and `else: index = 1` must align with `if nums[i] == nums[i+1] - 1` (not nested inside it)
  so broken streaks reset properly.
"""


class Solution:
    # 1. Optimal (Hash Set Sequence Start): O(n) time, O(n) space
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        max_streak = 0
        
        for num in num_set:
            # Only start counting if 'num' is the beginning of a sequence
            if (num - 1) not in num_set:
                current_num = num
                current_streak = 1
                
                while (current_num + 1) in num_set:
                    current_num += 1
                    current_streak += 1
                    
                max_streak = max(max_streak, current_streak)
                
        return max_streak

    # 2. Original draft (Sorting): O(n log n) time, O(1) extra space
    def longestConsecutive_original(self, nums: list[int]) -> int:
        '''
            nums.sort()
            index = 1 
            MAX = 0
            for i in range(len(nums)-1):
                if nums[i] != nums[i+1]:
                    if (nums[i]==nums[i+1]-1):
                        index = index +1
                        if MAX<index:
                            MAX = index
                        else:
                            index = 1
            return MAX
        '''
        if not nums:
            return 0

        nums.sort()
        streak = 1
        max_streak = 1
        for i in range(len(nums) - 1):
            if nums[i] != nums[i + 1]:
                if nums[i] + 1 == nums[i + 1]:
                    streak += 1
                    max_streak = max(max_streak, streak)
                else:
                    streak = 1
        return max_streak


def test_longest_consecutive_sequence():
    sol = Solution()
    for fn in (sol.longestConsecutive, sol.longestConsecutive_original):
        assert fn([100, 4, 200, 1, 3, 2]) == 4
        assert fn([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
        assert fn([1, 2, 0, 1]) == 3
        assert fn([0]) == 1
        assert fn([]) == 0