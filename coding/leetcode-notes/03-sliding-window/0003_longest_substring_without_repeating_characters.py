"""
LC 3 - Longest Substring Without Repeating Characters - Medium
https://leetcode.com/problems/longest-substring-without-repeating-characters/

Pattern:    sliding window (variable size + hash map / hash set)
Complexity: O(n) time, O(min(n, charset)) space (both optimal; index map avoids step-by-step shrinking)

Problem:
Given a string `s`, find the length of the longest substring without duplicate characters.

Hints:
1. Brute force checks all O(n²) substrings. Notice that if `s[left..right]` has a duplicate at
   `right`, shrinking `left` past the previous occurrence restores a valid window.
2. Expand `right` one character at a time while maintaining a window `[left, right]` with all
   unique characters (using a `set` to shrink step-by-step).
3. Store each character's most recent index (`last_seen[ch] = right`) so `left` can jump
   directly past the duplicate in O(1) without an inner `while` loop.

Key logic:
- Optimal (Sliding Window + Last-Seen Index Map): Maintain window boundaries `[left, right]` and a
  dictionary `last_seen` mapping each character to its latest index. When `ch` is already in
  `last_seen` at an index `>= left`, jump `left = last_seen[ch] + 1` so the duplicate is
  excluded in a single step. Update `last_seen[ch] = right` and maximize `right - left + 1`
  (O(n) time — at most n iterations total, O(min(n, charset)) space).
- Original version (Sliding Window + Hash Set): Maintain `seen` containing all characters in
  `s[left..right]`. While `s[right] in seen`, remove `s[left]` and increment `left` one step at
  a time until the duplicate is evicted, then add `s[right]` and update `count_max` (O(n) time —
  at most 2n operations total, O(min(n, charset)) space).

Pitfalls / follow-ups:
- In the index-map version, always guard with `last_seen[ch] >= left` (or `left = max(left, last_seen[ch] + 1)`)
  so an old occurrence *before* the current window (e.g., `"abba"` at the second `'a'`) never moves `left` backward.
- Substring vs. subsequence: substrings must be contiguous (`"pwwkew"` -> `"wke"` = `3`, not `"pwke"` = `4`).
- Empty string `""` must return `0`; spaces and symbols count as valid characters (`" "` -> `1`).
"""


class Solution:
    # 1. Optimal (Sliding Window + Last-Seen Index Map): O(n) time, O(min(n, charset)) space
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen = {}
        left = 0
        max_len = 0

        for right, ch in enumerate(s):
            if ch in last_seen and last_seen[ch] >= left:
                left = last_seen[ch] + 1
            last_seen[ch] = right
            max_len = max(max_len, right - left + 1)

        return max_len

    # 2. Original version (Sliding Window + Hash Set): O(n) time, O(min(n, charset)) space
    def lengthOfLongestSubstring_original(self, s: str) -> int:
        count_max = 0
        seen = set()
        left = 0  # Left boundary of the current substring
        
        for right in range(len(s)):
            # Shrink window from the left until s[right] is no longer in seen
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            
            seen.add(s[right])
            # Window size is (right - left + 1)
            count_max = max(count_max, right - left + 1)
            
        return count_max


def test_longest_substring_without_repeating_characters():
    sol = Solution()
    for fn in (sol.lengthOfLongestSubstring, sol.lengthOfLongestSubstring_original):
        assert fn("abcabcbb") == 3
        assert fn("bbbbb") == 1
        assert fn("pwwkew") == 3
        assert fn("abba") == 2
        assert fn("") == 0
        assert fn(" ") == 1