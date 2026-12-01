"""
LC 125 - Valid Palindrome - Easy
https://leetcode.com/problems/valid-palindrome/

Pattern:    two pointers (opposite ends) / string filtering
Complexity: O(n) time, O(1) space (optimal) | O(n) time, O(n) space (original)

Hints:
1. Filtering non-alphanumeric chars into a new list works in O(n) time, but uses O(n) extra space.
2. How can you compare characters from both ends in-place without allocating a new string/list?
3. Move `left` forward and `right` backward while `not s[i].isalnum()`, then compare `.lower()`.

Key logic:
- Optimal (Two Pointers): Place `left = 0` and `right = len(s) - 1`. Skip non-alphanumeric
  characters in-place from both ends and compare `s[left].lower() == s[right].lower()` until
  they meet (O(n) time, O(1) space).
- Original version: Lowercase `s`, keep only alphanumeric characters in `clean_s`, and check
  `clean_s == clean_s[::-1]` (O(n) time, O(n) space).

Pitfalls / follow-ups:
- Numbers count as alphanumeric (`isalnum()` is True for `'0'-'9'`), so `"0P"` returns `False`.
- Always keep `left < right` inside the inner skipping loops so strings with only punctuation
  (like `" "`) don't raise an `IndexError`.
"""


class Solution:
    # 1. Optimal (Two Pointers): O(n) time, O(1) space
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1

        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True

    # 2. Original version: O(n) time, O(n) space
    def isPalindrome_original(self, s: str) -> bool:
        #convert into lowercase
        s = s.lower()
        clean_s = []
        #remove all non-alphanum
        for i in s:
            if i.isalnum():
                clean_s.append(i)

        if clean_s == clean_s[::-1]:
            return True
        else:
            return False


def test_valid_palindrome():
    sol = Solution()
    for fn in (sol.isPalindrome, sol.isPalindrome_original):
        assert fn("A man, a plan, a canal: Panama") is True
        assert fn("race a car") is False
        assert fn(" ") is True
        assert fn("0P") is False