# HackerRank Guide

**Assumed format (HackerRank):** usually **2–4 coding problems in 60–120 min**, from easy to medium. Each problem gives you a **function stub to fill in**, plus visible and **hidden test cases**; you score per test case passed. Some HackerRank tests also add an SQL or data-processing question. Check the invite email for the exact number of questions and the time limit.

## Essentials

**1. Most problems = fill in a function.** Don't touch the given `main` code that reads input and prints output; just complete the function and `return` the answer (don't `print` it).

**2. Some problems = read the input yourself (stdin).** Keep this template in your head:
```python
import sys
data = sys.stdin.read().split()        # all tokens at once (fastest, safest)

# or line by line:
n = int(input())                        # one integer
nums = list(map(int, input().split()))  # a line of integers
s = input().strip()                     # a string
grid = [input().strip() for _ in range(n)]          # n lines
pairs = [tuple(map(int, input().split())) for _ in range(n)]
print(answer)                           # output
print(*result)                          # list → "1 2 3"
print("\n".join(map(str, result)))      # one per line
```

**3. Use "Run Code" with custom input** before "Submit". Hidden tests include big inputs, so check that your complexity fits:
| n up to | You need |
|---|---|
| 10³ | O(n²) is fine |
| 10⁵ | O(n log n) or O(n) |
| 10⁶+ | O(n), avoid recursion |

**4. Deep recursion crashes.** Python's default limit is ~1000 calls → use an iterative stack/queue for DFS on big inputs, or `sys.setrecursionlimit(10**6)`.

## Exam-day tactics

- **Read all the questions first (3 min).** Start with the one you're most sure of.
- **Correct brute force > unfinished optimal.** Partial test cases still score. Submit a working version first, then optimize.
- **Edge cases:** empty input, one element, all duplicates, negatives, the largest n.
- **Time box:** if you're stuck 10 min on one problem, move on and come back.
- **Check before submitting:** do you `return` (not `print`) in function-stub problems? Is the output format exact (spaces, newlines)?
- Use your Python cheat sheet: `Counter`, `defaultdict`, `deque`, `heapq`, `sorted(key=...)`, `enumerate`, `zip`.

Back to the [README](../README.md).
