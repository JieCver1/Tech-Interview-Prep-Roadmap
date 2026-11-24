# Tech Interview Roadmap (Python · ML · AI · SWE)

Everything to prepare for tech interviews, in two tracks:

- **🧩 Coding track:** the LeetCode problems I worked through for Python coding assessments (HackerRank, CodeSignal, LeetCode-style), organised into 12 patterns with explanations, tested solutions and the mistakes I made along the way.
- **🧠 Knowledge track:** the technical questions for **ML engineer, AI engineer (LLM) and software engineer** roles, plus behavioural: a checklist with free resources and a study page per role.

## Which file do I need?

| I want to… | Go to |
|---|---|
| Know what to study for an ML / AI / SWE role | [`KNOWLEDGE-MAP.md`](KNOWLEDGE-MAP.md) |
| Prepare answers to technical & behavioural questions | [`knowledge/`](knowledge/) |
| Learn a pattern (sliding window, heap, graphs…) | [`patterns/`](patterns/) |
| Look up Python syntax quickly | [`guides/python-cheatsheet.md`](guides/python-cheatsheet.md) |
| Prepare for HackerRank specifically | [`guides/hackerrank-guide.md`](guides/hackerrank-guide.md) |
| Avoid the usual mistakes | [`guides/common-mistakes.md`](guides/common-mistakes.md) |
| See working code | [`solutions/`](solutions/) |
| Print the cheat sheet | [`assets/Python-LeetCode-Cheatsheet.pdf`](assets/Python-LeetCode-Cheatsheet.pdf) |

## Repo structure

```
│  🧩 CODING TRACK
├── patterns/             12 pattern pages: template, picture, problems, explanations (HOW)
├── solutions/            tested Python solutions, grouped by pattern
├── tests/                pytest tests for every solution
│
│  🧠 KNOWLEDGE TRACK
├── KNOWLEDGE-MAP.md      what to know per role, checkboxes + free resources
├── knowledge/            one page per role: likely questions + your notes
│     00-shared-base · 01-ml-engineer · 02-ai-engineer · 03-software-engineer · 04-behavioural
│
│  SHARED
├── guides/               Python cheat sheet, HackerRank guide, common mistakes
└── assets/               printable cheat sheet
```

## How to use

1. **Fork** this repo so you can tick the checkboxes in your own copy.
2. Go through [`patterns/`](patterns/) in order (01 → 12). Each page lists its problems as checkboxes.
3. Try every problem **alone first** (max 25 min). Only then read the explanation and the code.
4. Keep a **mistakes log** and add your own lines to the cheat sheet's "My additions" section. It's the best thing to reread before the test.
5. For the technical interview rounds, tick [`KNOWLEDGE-MAP.md`](KNOWLEDGE-MAP.md) for your target role and write your own answers in the matching [`knowledge/`](knowledge/) page.

## Patterns

| # | Pattern | Core problems |
|---|---|---|
| 01 | [Hash map](patterns/01-hash-map.md) | 1, 49, 347 |
| 02 | [Two pointers](patterns/02-two-pointers.md) | 15 |
| 03 | [Sliding window](patterns/03-sliding-window.md) | 3 |
| 04 | [Prefix / suffix sums](patterns/04-prefix-sum.md) | 238 |
| 05 | [Stack](patterns/05-stack.md) | 20, 155, 394 |
| 06 | [Linked list](patterns/06-linked-list.md) | 206, 21, 141, 138 |
| 07 | [Intervals](patterns/07-intervals.md) | 56 |
| 08 | [Binary search](patterns/08-binary-search.md) | 33 |
| 09 | [Heap / top-k](patterns/09-heap.md) | 215, 973 |
| 10 | [Trees](patterns/10-trees.md) | 104, 102, 98, 236 |
| 11 | [Graphs](patterns/11-graphs.md) | 200, 207, 133 |
| 12 | [Design classes](patterns/12-design.md) | 146, 380, 1396 |

## Run the tests

```bash
pip install pytest
python -m pytest tests/
```

## Contributing

Found a bug, a cleaner solution or a better resource? Open an issue or a pull request.

## Disclaimer

This is a personal study plan shared to help others. Assessment formats differ between companies and change over time; always check your own invitation for the exact format.

## Credits

Problems are from [LeetCode](https://leetcode.com) and [HackerRank](https://www.hackerrank.com). Structure partly inspired by [SDE-Interview-and-Prep-Roadmap](https://github.com/aasthas2022/SDE-Interview-and-Prep-Roadmap).
