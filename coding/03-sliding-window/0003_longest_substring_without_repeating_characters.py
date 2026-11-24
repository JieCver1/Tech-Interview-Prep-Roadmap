"""
LC 3 · Longest Substring Without Repeating Characters · Medium
https://leetcode.com/problems/longest-substring-without-repeating-characters/

Pattern:    sliding window
Complexity: O(n) time, O(min(n, alphabet)) space.
"""

def lengthOfLongestSubstring(s):
    last, left, best = {}, 0, 0
    for r, c in enumerate(s):
        if c in last and last[c] >= left:
            left = last[c] + 1
        last[c] = r
        best = max(best, r - left + 1)
    return best


def test_longest_substring_without_repeating_characters():
    for s, ans in [("abcabcbb",3),("bbbbb",1),("pwwkew",3),("",0),("abba",2),("dvdf",3)]:
        assert lengthOfLongestSubstring(s) == ans, s
