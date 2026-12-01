# 05 · Stack

**When to use:** matching brackets, nesting, "next greater element", undo

**Picture:** A pile of plates: the last one on is the first one off (LIFO).

**Template:**
```python
stack = []
for c in s:
    if opens(c): stack.append(c)
    elif not stack or stack.pop() != match(c):
        return False
return not stack
```

[All patterns](../README.md)

**Problems:**
- [ ] [LC 20 · Valid Parentheses](0020_valid_parentheses.py)
- [ ] [LC 155 · Min Stack](0155_min_stack.py)
- [ ] [LC 394 · Decode String](0394_decode_string.py)
- [ ] LC 739 · Daily Temperatures _(practice, no solution yet)_
- [ ] LC 150 · Evaluate Reverse Polish Notation _(practice, no solution yet)_

**Common mistakes:**
- `pop()` on an empty stack → check `not stack` first
- Forgetting `return not stack` (leftover openers)

---

## LC 20 · Valid Parentheses (Easy)

**Pattern:** stack

**Key logic:** the most recently opened bracket must close first (LIFO). Push openers. On a closer, the stack top must be the matching opener. At the end the stack must be empty.

**Complexity:** O(n) time, O(n) space.

**Pitfalls:**
- A closer arriving with an empty stack (`"]"`) is invalid.
- Leftover openers at the end (`"("`) are invalid.
- Quick check: an odd length is always invalid.

---

**Code + tests:** [`0020_valid_parentheses.py`](0020_valid_parentheses.py)

---

## LC 155 · Min Stack (Medium)

**Pattern:** stack storing an auxiliary value

**Key logic:** each stack entry stores `(value, min of the stack up to here)`. The minimum for any stack state is fixed when that entry is pushed, so a pop automatically "restores" the previous minimum. All operations are O(1).

**Complexity:** O(1) per operation, O(n) space.

**Alternative:** a second stack that pushes only when `val <= current min`. It saves space, but use `<=`, not `<`, because duplicate minimums need to be kept.

---

**Code + tests:** [`0155_min_stack.py`](0155_min_stack.py)

---

## LC 394 · Decode String (Medium)

**Pattern:** stack (handles nesting)

**Key logic:** on `[`, push the context `(string built so far, repeat count)` and start fresh. On `]`, pop and compute `prev + cur * k`. Digits accumulate as `num*10 + d` to support multi-digit counts.

**Complexity:** O(output length) time and space.

**Pitfalls:**
- Multi-digit numbers like `10[a]`.
- Reset `num = 0` after pushing.
- In Java/C++, use a StringBuilder, because repeated string concatenation is quadratic.

---

**Code + tests:** [`0394_decode_string.py`](0394_decode_string.py)
