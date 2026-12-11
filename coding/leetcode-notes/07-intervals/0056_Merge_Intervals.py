"""
LC 0056 - Merge Intervals - Medium
https://leetcode.com/problems/merge-intervals/
Pattern:    Intervals & Greedy
Complexity: O(n log n) time, O(n) space (optimal) | O(n^2) time, O(n) space (pairwise scan)
Problem: Given a list of [start, end] intervals, merge all overlapping intervals and return the result.
Hints:
1. If intervals are sorted by start time, you only need to compare a new interval against the last merged one.
2. Two intervals overlap when the next interval starts on or before the current merged interval ends.
Key logic:
* Optimal (sort by start + single pass): Sort intervals by start time, then either merge into the last interval by extending its end or append a new non-overlapping interval.
* Original version (pairwise scan): Repeatedly check all other intervals for overlap and expand [start, end] until no more intervals merge in.
Pitfalls / follow-ups:
* Touching intervals like [1, 4] and [4, 5] overlap because 4 <= 4 -> [1, 5].
* Always use max(prev_end, end) when merging so an earlier wider interval like [1, 10] isn't shrunk by [2, 6].
"""

from typing import List


class Solution:
    # 1. Optimal (sort + single pass): O(n log n) time, O(n) space
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []

        # Sort by start time so overlapping intervals appear next to each other
        intervals.sort(key=lambda interval: interval[0])

        # Copy the first interval so mutating merged later doesn't touch intervals[0]
        merged: List[List[int]] = [intervals[0][:]]

        for start, end in intervals[1:]:
            last_interval = merged[-1]
            prev_end = last_interval[1]

            if start <= prev_end:
                # Overlaps (or touches): stretch the end as far right as needed
                last_interval[1] = max(prev_end, end)
            else:
                # Gap between intervals: start a new merged block
                merged.append([start, end])

        return merged

    # 2. Clearer pairwise version (no sorting, no mutating list while looping): O(n^2) time, O(n) space
    def merge_pairwise(self, intervals: List[List[int]]) -> List[List[int]]:
        n = len(intervals)
        visited = [False] * n
        merged: List[List[int]] = []

        for i in range(n):
            if visited[i]:
                continue

            visited[i] = True
            curr_start, curr_end = intervals[i][0], intervals[i][1]

            # Keep scanning until a pass finds no new overlapping intervals
            expanded = True
            while expanded:
                expanded = False
                for j in range(n):
                    if visited[j]:
                        continue
                    other_start, other_end = intervals[j][0], intervals[j][1]

                    # Two intervals [a, b] and [c, d] overlap if a <= d and c <= b
                    if curr_start <= other_end and other_start <= curr_end:
                        curr_start = min(curr_start, other_start)
                        curr_end = max(curr_end, other_end)
                        visited[j] = True
                        expanded = True

            merged.append([curr_start, curr_end])

        return merged


def test_merge():
    sol = Solution()
    cases = [
        ([[1, 3], [2, 6], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]),
        ([[1, 4], [4, 5]], [[1, 5]]),
        ([[1, 4], [2, 3]], [[1, 4]]),
    ]
    for fn in (sol.merge, sol.merge_pairwise):
        for raw, expected in cases:
            assert fn([iv[:] for iv in raw]) == expected