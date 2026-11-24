"""
LC 20 · Valid Parentheses · Easy
https://leetcode.com/problems/valid-parentheses/

Pattern:    stack
Complexity: O(n) time, O(n) space.
"""

def isValid(s):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for c in s:
        if c in pairs:
            if not stack or stack.pop() != pairs[c]:
                return False
        else:
            stack.append(c)
    return not stack


def test_valid_parentheses():
    assert isValid("()[]{}") and isValid("{[]}")
    assert not isValid("(]") and not isValid("(") and not isValid("]")
