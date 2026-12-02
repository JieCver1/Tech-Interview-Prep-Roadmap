# Tech Interview Prep Roadmap

Python coding practice and technical interview knowledge for **ML engineer, AI engineer, and software engineer** roles.

- 🧩 **[Coding](coding/README.md)**: LeetCode problems grouped into **13 patterns**. Each pattern folder has a template, a mental picture, common mistakes, and per-problem breakdowns. Every `.py` file is self-contained with structured study notes, optimal + original implementations, and `pytest` assertions.
- 🧠 **[Knowledge](knowledge/README.md)**: What to know per role, as a checklist with free resources, plus study pages with likely interview questions.
- 📘 **[Guides](guides/)**: [Python cheat sheet](guides/python-cheatsheet.md) · [Common mistakes](guides/common-mistakes.md)

---

## Structure

```text
├── README.md                         this roadmap & workflow overview
├── coding/
│   ├── README.md                     auto-generated index & progress tracker
│   ├── common.py                     ListNode, TreeNode, Node + helpers
│   ├── 01-hash-map/                  (7 solved)
│   │   ├── README.md                 pattern: when to use, template, mistakes, deep-dives
│   │   ├── 0001_two_sum.py           docstring notes + optimal/original solutions + tests
│   │   └── …
│   ├── 02-two-pointers/              (1 solved)
│   ├── 03-sliding-window/            (2 solved)
│   ├── 04-prefix-sum/                (1 solved)
│   ├── 05-stack/                     (2 solved)
│   ├── 06-linked-list/
│   ├── 07-intervals/
│   ├── 08-binary-search/
│   ├── 09-heap/
│   ├── 10-trees/
│   ├── 11-graphs/
│   ├── 12-design/
│   └── 13-strings/                   (1 solved — parsing, regex & format validation)
├── knowledge/
│   ├── README.md                     checklist by role + free resources
│   ├── 00-shared-base.md             Python, SQL, Git, complexity
│   ├── 01-ml-engineer.md
│   ├── 02-ai-engineer.md
│   ├── 03-software-engineer.md
│   └── 04-behavioural.md
├── guides/
│   ├── python-cheatsheet.md          stdlib snippets, Counter/re/heapq, "My additions"
│   ├── common-mistakes.md            real bugs hit while solving + fixes
│   └── hackerrank-guide.md
├── templates/
│   ├── problem_template.py           docstring (Problem/Hints/Key logic/Pitfalls) + pytest
│   └── pattern_template.md           pattern README + per-problem deep-dive card
├── scripts/
│   └── build_index.py                rebuilds coding/README.md from folders & docstrings
└── assets/                           printable cheat sheet (PDF)
```

---

## How to use

1. **Coding:** Work through the [patterns](coding/README.md) in order (`01` → `13`). Attempt each problem solo first (25 min cap), then compare against the **Optimal** and **Original** implementations and log any traps in [`guides/common-mistakes.md`](guides/common-mistakes.md).
2. **Knowledge:** Pick your target role in the [knowledge checklist](knowledge/README.md) and write concise, first-person answers on its study page.
3. **Cheat sheet:** Keep [`guides/python-cheatsheet.md`](guides/python-cheatsheet.md) open while practising and append new idioms to **"My additions"**.

---

## Add a problem

```bash
cp templates/problem_template.py coding/03-sliding-window/0424_longest_repeating_character_replacement.py
# fill in the docstring, optimal/original solutions, and test_<title>
python -m pytest                 # runs every problem's tests
python scripts/build_index.py    # updates coding/README.md
```

- **File naming:** `<4-digit LC number>_<snake_case_title>.py` (e.g., `0125_valid_palindrome.py`) so files sort numerically and run standalone.
- **Solution order:** Place the **optimal** method first (`solve`), followed by any earlier/brute-force draft (`solve_original`) so both are tested together.
- **New pattern:** Create `coding/<NN>-<pattern-name>/` with a `README.md` copied from `templates/pattern_template.md`.

---

## Run the tests

```bash
pip install pytest
python -m pytest -v
```

---

## Contributing

Bug fixes, cleaner solutions, new problems, and better resources are welcome—open an issue or pull request following the templates in `templates/`.

## Disclaimer & credits

A personal study collection shared to help others. Assessment formats differ between companies and change over time. Problems are from [LeetCode](https://leetcode.com) and structure partly inspired by [SDE-Interview-and-Prep-Roadmap](https://github.com/aasthas2022/SDE-Interview-and-Prep-Roadmap).
## Notion sync

Every push that changes `coding/leetcode-notes/` runs [`.github/workflows/notion-sync.yml`](.github/workflows/notion-sync.yml), which updates a Notion tracker database through [`scripts/sync_notion.py`](scripts/sync_notion.py). Rows are matched by **LC #**: the repo fills Problem, Difficulty, Pattern, Link, GitHub Code and Optimal Logic, moves "To do" to "Done", and leaves manual columns (confidence, mistake log, time taken) alone.

To use it in your fork: create a Notion integration, connect it to your tracker database, and add two repository secrets, `NOTION_TOKEN` and `NOTION_DATABASE_ID`. Check parsing locally with `python scripts/sync_notion.py --dry-run`.
