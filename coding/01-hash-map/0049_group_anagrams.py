"""
LC 49 · Group Anagrams · Medium
https://leetcode.com/problems/group-anagrams/

Pattern:    hash map with a canonical key
Complexity: O(n·k) with the count key (n words, max length k). O(n·k log k) with the sorted key. O(n·k) space.
"""
from collections import defaultdict


def groupAnagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        count = [0] * 26
        for c in s:
            count[ord(c) - 97] += 1
        groups[tuple(count)].append(s)
    return list(groups.values())


def test_group_anagrams():
    res = groupAnagrams(["eat","tea","tan","ate","nat","bat"])
    assert sorted(map(sorted, res)) == sorted(map(sorted, [["bat"],["nat","tan"],["ate","eat","tea"]]))
