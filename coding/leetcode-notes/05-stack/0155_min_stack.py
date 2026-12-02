"""
LC 155 - Min Stack - Medium
https://leetcode.com/problems/min-stack/

Pattern:    stack (auxiliary running-minimum stack)
Complexity: O(1) time per operation (push, pop, top, getMin), O(n) space

Problem:
Design a stack that supports `push`, `pop`, `top`, and retrieving the minimum element in
constant `O(1)` time.

Hints:
1. Calling `min(self.stack)` inside `getMin()` takes O(n) time, violating the O(1) requirement.
2. Storing a single `self.min_val` variable breaks when the current minimum is popped—how do we
   know what the *previous* minimum was?
3. Maintain a parallel `min_stack` (or store `(val, current_min)` tuples) so every stack height
   remembers the minimum element at or below that level.

Key logic:
- Optimal (Two Synchronized Stacks): Maintain `stack` for actual values and `min_stack` where
  `min_stack[-1]` always holds the minimum of all elements currently in `stack`. On `push(val)`,
  push `val` to `stack` and `min(val, min_stack[-1])` to `min_stack`. On `pop()`, pop both stacks
  together so `getMin()` simply returns `min_stack[-1]` in O(1) time.
- Space-optimized variant: Only push onto `min_stack` when `val <= min_stack[-1]`, and only pop
  `min_stack` when `stack.pop() == min_stack[-1]` (using `<=` so duplicate minimums aren't lost).

Pitfalls / follow-ups:
- In the space-optimized variant, using `<` instead of `<=` when pushing duplicates of the minimum
  (e.g., `push(0), push(0), pop()`) causes `min_stack` to become empty prematurely on the first `pop()`.
  Synchronizing both stacks on every `push`/`pop` avoids this bug completely with the same O(n) worst-case space.
- `pop()`, `top()`, and `getMin()` are guaranteed by constraints to be called only on non-empty stacks.
"""


class MinStack:
    # Optimal (Synchronized Min Stack): O(1) time per op, O(n) space
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        current_min = val if not self.min_stack else min(val, self.min_stack[-1])
        self.min_stack.append(current_min)

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


def test_min_stack():
    obj = MinStack()
    obj.push(-2)
    obj.push(0)
    obj.push(-3)
    assert obj.getMin() == -3
    obj.pop()
    assert obj.top() == 0
    assert obj.getMin() == -2

    # Duplicate minimums edge case
    dup = MinStack()
    dup.push(0)
    dup.push(1)
    dup.push(0)
    assert dup.getMin() == 0
    dup.pop()
    assert dup.getMin() == 0