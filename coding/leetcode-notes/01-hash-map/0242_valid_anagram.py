"""
LC 242 - Valid Anagram - Easy
https://leetcode.com/problems/valid-anagram/

Pattern:    hash map (frequency counting) / sorting
Complexity: O(n) time, O(1) space (hash map) | O(n log n) time, O(n) space (sorting)

Hints:
1. If two strings have different lengths, they can never be anagrams.
2. Approach 1 (Sorting): Anagrams become identical once their characters are sorted.
3. Approach 2 (Hash Map): Count character frequencies in `s` and subtract while scanning `t`.

Key logic:
- Original idea (Sorting): Sort both strings so any anagram pair produces the exact same
  character sequence (`sorted(s) == sorted(t)`). Simple, readable, O(n log n).
- Optimal (Hash Map): Count occurrences of each char in `s`, then decrement for `t`.
  Drops runtime from O(n log n) to O(n).

Pitfalls / follow-ups:
- Always check `len(s) != len(t)` upfront to exit in O(1).
- `sorted(s)` returns a list, so `"".join(...)` isn't needed for equality checks.
- Follow-up ("Unicode characters?"): Both `sorted(s)` and `dict`/`Counter` handle Unicode
  naturally, whereas a fixed `[0] * 26` array only works for lowercase a–z.
"""


class Solution:
    # Optimal: O(n) time, O(1) space (at most 26 lowercase letters)
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # Count: empty dictionary (dict), stores key: value pairs
        count = {}
        for ch in s:
            # count.get(ch, 0): Looks up ch in the count dictionary.
            # If ch exists, it returns its current count.
            # If ch does not exist yet, instead of throwing a KeyError, it returns the fallback default value 0

            # count[ch]: store the frequency of the letter ch
            count[ch] = count.get(ch, 0) + 1

        for ch in t:
            # if letter never have been in string s
            if count.get(ch, 0) == 0:
                return False
            count[ch] -= 1

        return True

    # Original version: O(n log n) time, O(n) space
    def isAnagram_sorting(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return sorted(s) == sorted(t)


def test_valid_anagram():
    sol = Solution()
    for fn in (sol.isAnagram, sol.isAnagram_sorting):
        assert fn("anagram", "nagaram") is True
        assert fn("rat", "car") is False
        assert fn("a", "ab") is False