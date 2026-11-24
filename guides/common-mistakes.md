# Common Mistakes (real ones, made while practising)

Each entry: what went wrong → why → the fix.

## Python basics

| Mistake | Why it's wrong | Fix |
|---|---|---|
| `count = []` then `count[x] = 1` | `[]` is a **list**: you can't use any number as an index → IndexError | Use a dict: `count = {}` |
| `count[x] = +1` to increment | `= +1` **sets** the value to positive 1 | `count[x] = count.get(x, 0) + 1` or `defaultdict(int)` |
| `count[x] += 1` on a new key | KeyError: the key doesn't exist yet | `.get(x, 0) + 1`, `defaultdict(int)` or `Counter` |
| `x in my_list` inside a loop | O(n) per check → O(n²) overall | Use a `set`: `x in my_set` is O(1) |
| Naming a variable `max`, `min`, `sum`, `list` | Hides the built-in function | Use `best`, `total`, `items`… |
| `[[]] * n` / `[[0]*C]*R` | Every row is the **same** list | `[[] for _ in range(n)]` |
| `a = a.sort()` | `.sort()` returns `None` | `a.sort()` or `a = sorted(a)` |
| `s[0]` on the first line | Crashes on empty input | Check `if not s:` first, or design the loop so it isn't needed |
| Using a list as a dict key | Lists are unhashable | Convert to `tuple(lst)` or `"".join(lst)` |

## Useful Python facts that came up

- **`not stack`** means "the stack is empty" (empty containers, `0` and `None` are False). Same as `len(stack) == 0`. Python has no `isEmpty()`.
- **`A or B` returns a value**, not just True/False: the first truthy one. `tail.next = a or b` attaches whichever list isn't `None`.
- **Short-circuit:** `if not stack or stack.pop() != x` never calls `pop()` on an empty stack, because `or` stops at the first True.
- **`"".join(sorted(s))`**: `sorted(s)` returns a list of characters, and `"".join` glues them back into a string. Great as an anagram key.
- **A dict as a lookup table** replaces long `if/elif` chains, e.g. `{")": "(", "]": "[", "}": "{"}` for brackets.

## Algorithm mistakes

### Longest Substring Without Repeating Characters (LC 3)
- ❌ Only comparing with the **previous** character catches `"aa"` but not `"aba"`. A repeat can be anywhere in the window.
- ❌ Filling a `record` list but never using it to decide anything, and never removing from it.
- ✅ Sliding window: a **set of the characters currently in the window**. While the new char is in the set, remove `s[left]` and move `left` forward.
- ⚠️ Dict "jump" version: you need `last[c] >= left`, or `left` can jump **backwards** (`"abba"`).

### 3Sum (LC 15)
- ❌ `for b in range(a, n)` reuses the same element. Inner loops must start at `outer + 1`.
- ❌ Returning duplicate triplets in different orders.
- ❌ Three nested loops: O(n³), too slow.
- ✅ Sort, fix one number, then two pointers on the rest; skip duplicates with `nums[i] == nums[i-1]`.

### Top K Frequent Elements (LC 347)
- ✅ Count with a dict, then use one of:
  - sort the keys by count: O(n log n)
  - a **min**-heap of size k: O(n log k)
  - **bucket sort** with the frequency as the index: O(n)
- 🧠 Why a min-heap for the *largest* k: the weakest member sits at the top, ready to be thrown out ("VIP room with k seats").

### Merge Two Sorted Lists (LC 21)
- ❓ Why `return dummy.next` and not `tail.next`? `tail` moves to the end while building, but `dummy` stays fixed before the head.
- ✅ `while a and b:` loops until either list runs out; then `tail.next = a or b` attaches the leftover, which is already sorted.

## Interview habits

- Present **brute force → better → optimal**, with complexities. "Best" also means easy to explain.
- Test edge cases before submitting: empty input, one element, all duplicates, a non-adjacent repeat (`"aba"`).
- A correct brute force beats an unfinished optimal solution: partial test cases still score.
