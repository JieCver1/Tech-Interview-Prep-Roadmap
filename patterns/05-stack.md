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

[All patterns](README.md) · [Repo home](../README.md)

**Problems:**
- [ ] LC 20. Valid Parentheses — explained below
- [ ] LC 155. Min Stack — explained below
- [ ] LC 394. Decode String — explained below
- [ ] LC 739 Daily Temperatures
- [ ] LC 150 Evaluate Reverse Polish Notation

**Common mistakes:**
- `pop()` on an empty stack → check `not stack` first
- Forgetting `return not stack` (leftover openers)

---

### 20. Valid Parentheses (Easy)

**Pattern:** stack

**Key logic:** the most recently opened bracket must close first (LIFO). Push openers. On a closer, the stack top must be the matching opener. At the end the stack must be empty.

**Complexity:** O(n) time, O(n) space.

**Pitfalls:**
- A closer arriving with an empty stack (`"]"`) is invalid.
- Leftover openers at the end (`"("`) are invalid.
- Quick check: an odd length is always invalid.

```python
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
```

---

### 155. Min Stack (Medium)

**Pattern:** stack storing an auxiliary value

**Key logic:** each stack entry stores `(value, min of the stack up to here)`. The minimum for any stack state is fixed when that entry is pushed, so a pop automatically "restores" the previous minimum. All operations are O(1).

**Complexity:** O(1) per operation, O(n) space.

**Alternative:** a second stack that pushes only when `val <= current min`. It saves space, but use `<=`, not `<`, because duplicate minimums need to be kept.

```python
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
```

---

### 394. Decode String (Medium)

**Pattern:** stack (handles nesting)

**Key logic:** on `[`, push the context `(string built so far, repeat count)` and start fresh. On `]`, pop and compute `prev + cur * k`. Digits accumulate as `num*10 + d` to support multi-digit counts.

**Complexity:** O(output length) time and space.

**Pitfalls:**
- Multi-digit numbers like `10[a]`.
- Reset `num = 0` after pushing.
- In Java/C++, use a StringBuilder, because repeated string concatenation is quadratic.

```python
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
```
