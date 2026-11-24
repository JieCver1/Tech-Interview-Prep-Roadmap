"""
LC 155 · Min Stack · Medium
https://leetcode.com/problems/min-stack/

Pattern:    stack storing an auxiliary value
Complexity: O(1) per operation, O(n) space.
"""

class MinStack:
    def __init__(self):
        self.st = []  # (value, min so far)
    def push(self, val):
        self.st.append((val, min(val, self.st[-1][1]) if self.st else val))
    def pop(self):
        self.st.pop()
    def top(self):
        return self.st[-1][0]
    def getMin(self):
        return self.st[-1][1]


def test_min_stack():
    ms = MinStack(); ms.push(-2); ms.push(0); ms.push(-3)
    assert ms.getMin() == -3
    ms.pop()
    assert ms.top() == 0 and ms.getMin() == -2
