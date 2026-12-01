"""
LC 0000 - Problem Title - Easy|Medium|Hard
https://leetcode.com/problems/problem-slug/

Pattern:    <pattern name>
Complexity: O(?) time, O(?) space (optimal) | O(?) time, O(?) space (original)

Problem: description

Hints:
1. <Nudge 1 — e.g., why brute force is slow>
2. <Nudge 2 — e.g., the data structure or invariant that unlocks it>

Key logic:
- Optimal (<approach>): <Core insight in 2–3 lines: why this approach works and how it avoids redundant work.>
- Original version: <Core insight of original approach.>

Pitfalls / follow-ups:
- <Edge case 1>
- <Follow-up question or alternative complexity>
"""

from typing import List


class Solution:
    # 1. Optimal (<approach>): O(?) time, O(?) space
    def solve(self, nums: List[int]) -> int:
        pass

    # 2. Original version: O(?) time, O(?) space
    def solve_original(self, nums: List[int]) -> int:
        pass


def test_problem_title():
    sol = Solution()
    for fn in (sol.solve, sol.solve_original):
        assert fn([]) == 0