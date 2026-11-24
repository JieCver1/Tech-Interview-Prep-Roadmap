# Tech Interview Prep

Python coding practice and technical interview knowledge for **ML engineer, AI engineer and software engineer** roles.

| | |
|---|---|
| 🧩 **[Coding](coding/README.md)** | LeetCode problems grouped into 12 patterns. Each pattern has a template, a picture to remember it and common mistakes; each problem has an explanation, a Python solution and tests. |
| 🧠 **[Knowledge](knowledge/README.md)** | What to know per role, as a checklist with free resources, plus study pages with likely interview questions. |
| 📘 **[Guides](guides/)** | [Python cheat sheet](guides/python-cheatsheet.md) · [HackerRank guide](guides/hackerrank-guide.md) · [Common mistakes](guides/common-mistakes.md) |

## Structure

```
coding/
├── README.md                     index of every problem (auto-generated)
├── common.py                     ListNode, TreeNode, Node + helpers
├── 01-hash-map/
│   ├── README.md                 pattern: when to use, template, mistakes, explanations
│   ├── 0001_two_sum.py           solution + tests in one file
│   └── …
└── … 12 pattern folders
knowledge/
├── README.md                     checklist by role + free resources
├── 00-shared-base.md             Python, SQL, Git, complexity
├── 01-ml-engineer.md
├── 02-ai-engineer.md
├── 03-software-engineer.md
└── 04-behavioural.md
guides/                           cheat sheet, HackerRank guide, common mistakes
templates/                        templates for a new problem / pattern
scripts/build_index.py            rebuilds coding/README.md
assets/                           printable cheat sheet (PDF)
```

## How to use

1. **Coding:** go through the [patterns](coding/README.md) in order (01 → 12). Try each problem alone first (max 25 min), then read the explanation and the code.
2. **Knowledge:** pick your target role in the [knowledge checklist](knowledge/README.md) and write your own short answers on its study page.
3. Keep a mistakes log and add to the cheat sheet's "My additions" section as you go.

## Add a problem

```bash
cp templates/problem_template.py coding/03-sliding-window/0424_longest_repeating_character_replacement.py
# fill in the docstring, solution and test
python -m pytest                 # runs every problem's tests
python scripts/build_index.py    # updates the problem index
```

Files are named `<4-digit LC number>_<title>.py`, so they sort by number and each one runs on its own. A new pattern is a new numbered folder with a `README.md` from `templates/pattern_template.md`.

## Run the tests

```bash
pip install pytest
python -m pytest
```

## Contributing

Bug fixes, cleaner solutions, new problems and better resources are welcome: open an issue or a pull request following the templates above.

## Disclaimer & credits

A personal study collection shared to help others. Assessment formats differ between companies and change over time. Problems are from [LeetCode](https://leetcode.com) and [HackerRank](https://www.hackerrank.com); structure partly inspired by [SDE-Interview-and-Prep-Roadmap](https://github.com/aasthas2022/SDE-Interview-and-Prep-Roadmap).
