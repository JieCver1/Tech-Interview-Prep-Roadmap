"""
LC 394 · Decode String · Medium
https://leetcode.com/problems/decode-string/

Pattern:    stack (handles nesting)
Complexity: O(output length) time and space.
"""

def decodeString(s):
    stack, cur, num = [], "", 0
    for c in s:
        if c.isdigit():
            num = num * 10 + int(c)
        elif c == '[':
            stack.append((cur, num))
            cur, num = "", 0
        elif c == ']':
            prev, k = stack.pop()
            cur = prev + cur * k
        else:
            cur += c
    return cur


def test_decode_string():
    assert decodeString("3[a]2[bc]") == "aaabcbc"
    assert decodeString("3[a2[c]]") == "accaccacc"
    assert decodeString("10[a]") == "a" * 10
