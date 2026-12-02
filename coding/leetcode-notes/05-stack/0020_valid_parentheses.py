"""
LC 20 - Valid Parentheses - Easy
https://leetcode.com/problems/valid-parentheses/

Pattern:    stack (LIFO matching)
Complexity: O(n) time, O(n) space

Problem:
Given a string `s` containing just the characters `'('`, `')'`, `'{'`, `'}'`, `'['` and `']'`,
determine if the input string is valid (every open bracket must be closed by the same type
of bracket in the correct LIFO order).

Hints:
1. The last opening bracket seen must be the first one closed (Last-In, First-Out → stack).
2. Map each closing bracket to its corresponding opening bracket for O(1) lookup.
3. At the end of the scan, verify that no unclosed opening brackets remain on the stack.

Key logic:
- Optimal (Stack + Closing-to-Opening Map): Push opening brackets onto `stack`. When encountering
  a closing bracket (`char in mapping`), verify `stack` is non-empty and `stack.pop() == mapping[char]`.
  Return `not stack` at the end so leftover opening brackets return `False` (O(n) time, O(n) space).

Pitfalls / follow-ups:
- Strings starting with a closing bracket (e.g., `"]"`) would raise `IndexError` on `stack.pop()`
  without checking `if not stack:` first.
- Strings with only opening brackets (e.g., `"((("`) pass the loop without mismatching, so returning
  `not stack` (rather than `True`) is required.
- Odd-length strings (`len(s) % 2 == 1`) can never be valid and can be rejected in O(1) upfront.
"""


class Solution:
    # Optimal (Stack + Mapping): O(n) time, O(n) space
    def isValid(self, s: str) -> bool:
        #O(n),O(n)
        stack = []
        # matching dictionary: closing bracket as key and open bracket as value
        mapping = {")": "(", "}": "{", "]": "["}

        for char in s:
            # Checks if there is no opening bracket waiting to be closed
            # Closing Bracket ), ], }
            if char in mapping:
                
                # Checks if there is no opening bracket waiting to be closed
                if not stack or stack.pop() != mapping[char]:
                    return False
            else:
                # add open bracket inside stack
                stack.append(char)
        #if stack is empty then "not stack" return true    
        return not stack


def test_valid_parentheses():
    sol = Solution()
    assert sol.isValid("()") is True
    assert sol.isValid("()[]{}") is True
    assert sol.isValid("(]") is False
    assert sol.isValid("([])") is True
    assert sol.isValid("]") is False
    assert sol.isValid("((") is False