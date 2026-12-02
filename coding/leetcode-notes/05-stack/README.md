# 05 · Stack

**When to use:** matching/nested brackets (`()[]{}`), Last-In First-Out (LIFO) reversal/undo, expression evaluation, or tracking running state synchronized with stack depth

**Picture:** A spring-loaded stack of plates: you can only add to or remove from the very top.

**Template:**
```python
stack = []
mapping = {")": "(", "}": "{", "]": "["}

for ch in s:
    if ch in mapping:
        if not stack or stack.pop() != mapping[ch]:
            return False
    else:
        stack.append(ch)
return not stack
```

**Typical Complexity:** `O(n)` time (`O(1)` per push/pop), `O(n)` space

[All patterns](../README.md)

**Problems:**
- [x] [LC 20 · Valid Parentheses](0020_valid_parentheses.py)
- [x] [LC 155 · Min Stack](0155_min_stack.py)
- [ ] LC 150 · Evaluate Reverse Polish Notation *(practice, no solution yet)*
- [ ] LC 739 · Daily Temperatures *(practice, no solution yet)*

**Common mistakes:**
- Calling `stack.pop()` or `stack[-1]` without checking `if not stack:` first (`IndexError` on leading closing brackets)
- Returning `True` at the end of `LC 20` instead of `not stack` (leaving unclosed opening brackets like `"((("` undetected)

---

## LC 20 · Valid Parentheses (Easy)

**Pattern:** stack (LIFO matching)

**Key logic:** push every opening bracket onto `stack`. When encountering a closing bracket (`char in mapping`), verify `stack` is non-empty and `stack.pop() == mapping[char]`. Return `not stack` at the end so any unclosed opening brackets return `False`.

**Complexity:** O(n) time, O(n) space.

**Pitfalls / follow-ups:**
- Strings starting with a closing bracket (`"]"`) raise `IndexError` without checking `if not stack:` before `.pop()`.
- Strings with only opening brackets (`"(("`) pass the loop without mismatching, requiring `return not stack`.

---

**Code + tests:** [`0020_valid_parentheses.py`](0020_valid_parentheses.py)

---

## LC 155 · Min Stack (Medium)

**Pattern:** stack (auxiliary running-minimum stack)

**Key logic:** maintain two synchronized stacks: `stack` for pushed values and `min_stack` where `min_stack[-1]` always stores the minimum of all elements at or below that depth. On `push(val)`, push `val` to `stack` and `min(val, min_stack[-1])` to `min_stack`; on `pop()`, pop both together so `getMin()` returns `min_stack[-1]` in O(1).

**Complexity:** O(1) time per operation (`push`, `pop`, `top`, `getMin`), O(n) space.

**Pitfalls / follow-ups:**
- In the space-optimized variant (pushing onto `min_stack` only on new minimums), use `val <= min_stack[-1]` rather than `<` so duplicate minimums (`push(0), push(0), pop()`) don't pop `min_stack` prematurely.

---

**Code + tests:** [`0155_min_stack.py`](0155_min_stack.py)