"""
LC 49 - Group Anagrams - Medium
https://leetcode.com/problems/group-anagrams/

Pattern:    hash map (canonical key grouping)
Complexity: O(n * k) time, O(n * k) space (n = number of strings, k = max string length)

Problem:
Given an array of strings `strs`, group the anagrams together. You can return the answer
in any order.

Hints:
1. Two strings are anagrams if and only if they share the exact same character multiset.
2. Convert each word into a canonical hashable key so all its anagrams map to the same bucket.
3. Sorting each word gives O(k log k) per word; counting a–z frequencies in a 26-int tuple drops it to O(k).

Key logic:
- Optimal (26-Count Tuple Key): For each string, count occurrences of `'a'` through `'z'` in a
  26-element array (`counts[ord(ch) - ord('a')] += 1`), convert it to an immutable `tuple(counts)`
  so it can be hashed as a dictionary key, and append the string to `counter[key]` (O(n * k) time).
- Alternative (Sorted String Key): Group by `''.join(sorted(s))` — simpler to write, O(n * k log k) time.

Pitfalls / follow-ups:
- Python `list` objects are unhashable (`TypeError: unhashable type: 'list'`), so `counts` must be
  converted with `tuple(counts)` before using it as a dict key.
- `counter.setdefault(key, []).append(i)` avoids checking `if key not in counter:` before appending.
- Follow-up ("Unicode characters instead of lowercase a–z?"): A fixed 26-slot array fails on Unicode;
  use `''.join(sorted(s))` or `frozenset(Counter(s).items())` as the canonical key instead.
"""


class Solution:
    # Optimal (26-Count Tuple Key): O(n * k) time, O(n * k) space
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # idea: sub-group the group
        # use counter here maybe is better, because of type anagrams
      
        # record the count of each string, using dictionary
        counter = {} #key=count, value=list of string
        for i in strs:
                counts = [0] * 26
                for j in i:
                    counts[ord(j) - ord("a")] += 1
                #make it tuple key
                key = tuple(counts)
                counter.setdefault(key, []).append(i)
        return list(counter.values())


def test_group_anagrams():
    sol = Solution()
    res = sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted(sorted(group) for group in res) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert sol.groupAnagrams([""]) == [[""]]
    assert sol.groupAnagrams(["a"]) == [["a"]]