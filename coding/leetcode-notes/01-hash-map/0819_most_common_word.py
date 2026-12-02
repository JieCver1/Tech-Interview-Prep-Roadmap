"""
LC 819 - Most Common Word - Easy
https://leetcode.com/problems/most-common-word/

Pattern:    hash set + hash map (normalization + frequency count)
Complexity: O(n + m) time, O(n + m) space (n = len(paragraph), m = total chars in banned)

Problem:
Given a string `paragraph` and a string array of `banned` words, return the most frequent
word that is not banned. It is guaranteed there is at least one non-banned word, and the
answer is unique (case-insensitive, returned in lowercase).

Hints:
1. Punctuation can appear directly between words without spaces (e.g., `"a,b"`), so plain `.split()` fails.
2. Convert `banned` into a `set` so checking whether each word is banned takes O(1) instead of O(m).
3. Extract lowercase alphabetic tokens with `re.findall(r"[a-z]+", paragraph.lower())`, count non-banned
   words with `Counter`, and return the top word.

Key logic:
- Optimal (Regex Tokenize + Set + Counter): Convert `banned` to `banned_set` for O(1) membership
  checks. Lowercase `paragraph` and extract contiguous `[a-z]+` tokens with `re.findall` so all
  punctuation is stripped cleanly. Count frequencies of allowed words via `Counter` and return
  `counts.most_common(1)[0][0]` (O(n + m) time, O(n + m) space).

Pitfalls / follow-ups:
- Trap: Inputs like `"a, a, a, a, b,b,b,c, c"` have commas without spaces (`"b,b,b,c"`). Calling
  `paragraph.split()` and stripping punctuation leaves `"b,b,b,c"` merged as one token; `re.findall(r"[a-z]+", ...)`
  (or replacing non-letters with spaces before `.split()`) splits it cleanly.
- Convert `banned` to a `set` *before* filtering words so lookups are O(1) rather than O(len(banned)).
- Follow-up ("Without `re`?"): Replace every non-alphabetic character (`not ch.isalpha()`) with `' '`,
  then `.lower().split()` in a single O(n) pass.
"""

# (Regular Expressions) module, it scans text from left to right and returns a list of all substrings that match the pattern
import re
from collections import Counter


class Solution:
    # Optimal (Regex Tokenize + Set + Counter): O(n + m) time, O(n + m) space
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
       # Set, because set is quicker and use hash table
        banned_set = set(banned)
        
        # Lowercase and extract only alphabetic words (strips all punctuation)
        # Find every match in the string and collect them into a Python list
        words = re.findall(r"[a-z]+", paragraph.lower())
        
        # Count frequencies of non-banned words
        # Counter(...), it automatically loops through them and builds a dictionary mapping each item $\rightarrow$ its count
        # Result: Counter({'bob': 1, 'a': 1, 'ball': 1})
        counts = Counter(word for word in words if word not in banned_set)
        
        # Return the word with the highest frequency
        return counts.most_common(1)[0][0]


def test_most_common_word():
    sol = Solution()
    assert sol.mostCommonWord("Bob hit a ball, the hit BALL flew far after it was hit.", ["hit"]) == "ball"
    assert sol.mostCommonWord("a, a, a, a, b,b,b,c, c", ["a"]) == "b"
    assert sol.mostCommonWord("a.", []) == "a"