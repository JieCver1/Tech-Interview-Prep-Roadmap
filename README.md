# Tech Interview Prep Roadmap

Python coding practice and technical interview knowledge for **ML engineer, AI engineer, and software engineer** roles.

- 🧩 **[Coding](coding/leetcode-notes/README.md)**: LeetCode problems grouped into **17 patterns** (matching your Notion tracker 1-to-1). Each pattern folder has a `README.md` (when to use, mental picture, template, common mistakes) and a single Jupyter notebook (`<pattern>.ipynb`) with structured study notes, synced Notion status (`Done` / `Retry` / `To do`), optimal + original implementations, and self-running assertions.
- 🧠 **[Knowledge](knowledge/README.md)**: What to know per role, as a checklist with free resources, plus study pages with likely interview questions.
- 📘 **[Guides](guides/)**: [Python cheat sheet](guides/python-cheatsheet.md) · [Common mistakes](guides/common-mistakes.md) · [Notion sync setup](guides/notion-sync-setup.md)

---

## Structure

```text
├── README.md                         this roadmap & workflow overview
├── coding/
│   ├── common.py                     ListNode, TreeNode, Node + helpers
│   └── leetcode-notes/
│       ├── README.md                 auto-generated index, status summary & progress tracker
│       ├── 01-hash-map/              (8 problems)
│       │   ├── README.md             pattern: when to use, template, mistakes, deep-dives
│       │   └── 01-hash-map.ipynb     all pattern problems: notes + solutions + tests
│       ├── 02-two-pointers/          (1 problem)
│       ├── 03-sliding-window/        (2 problems)
│       ├── 04-prefix-sum/            (1 problem)
│       ├── 05-stack/                 (2 problems)
│       ├── 06-linked-list/           (starter notebook)
│       ├── 07-intervals/             (1 problem — Intervals & Greedy)
│       ├── 08-binary-search/         (starter notebook)
│       ├── 09-heap/                  (starter notebook)
│       ├── 10-trees/                 (starter notebook)
│       ├── 11-graphs/                (starter notebook)
│       ├── 12-design/                (1 problem — Matrix & Design)
│       ├── 13-strings/               (2 problems — Strings & Regex)
│       ├── 14-dynamic-prog/          (1 problem — Dynamic Programming)
│       ├── 15-backtracking/          (starter notebook — Backtracking)
│       ├── 16-sql/                   (starter notebook — SQL with sqlite3 helper)
│       └── 17-timed-mock/            (starter notebook — Timed mock)
├── knowledge/
│   ├── README.md                     checklist by role + free resources
│   ├── 00-shared-base.md             Python, SQL, Git, complexity
│   ├── 01_ml_engineer_study_interview_guide.md
│   ├── 02_ai_engineer_study_interview_guide.md
│   ├── 03-software-engineer.md
│   └── 04-behavioural.md
├── guides/
│   ├── python-cheatsheet.md          stdlib snippets, Counter/re/heapq, "My additions"
│   ├── common-mistakes.md            real bugs hit while solving + fixes
│   └── notion-sync-setup.md          10-minute GitHub Action → Notion tracker guide
├── templates/
│   ├── problem_template.py           legacy standalone problem template
│   └── pattern_template.md           pattern README + per-problem deep-dive card
├── scripts/
│   ├── build_index.py                rebuilds coding/leetcode-notes/README.md from notebooks
│   ├── sync_notion.py                syncs problems & status with Notion (push & --pull-status)
│   └── test_notebooks.py             runs all code cells across every pattern notebook
└── assets/                           printable cheat sheet (PDF)
```

---

## How to use

1. **Coding:** Work through the [patterns](coding/leetcode-notes/README.md) in order (`01` → `17`). Open the pattern's `.ipynb` notebook in VS Code or Jupyter, attempt each problem solo first (15 min Easy / 25 min Medium / 40 min Hard), then compare against the **Optimal** and **Original** implementations and log any traps in [`guides/common-mistakes.md`](guides/common-mistakes.md).
2. **Track status:** Mark each problem cell `- **Status:** Done`, `Retry` (or `Redo`), or `To do`. Running `build_index.py` updates the status badges in [`coding/leetcode-notes/README.md`](coding/leetcode-notes/README.md), and pushing to `main` syncs the status to Notion automatically.
3. **Knowledge:** Pick your target role in the [knowledge checklist](knowledge/README.md) and write concise, first-person answers on its study page.
4. **Cheat sheet:** Keep [`guides/python-cheatsheet.md`](guides/python-cheatsheet.md) open while practising and append new idioms to **"My additions"**.

---

## Add a problem

Open the matching pattern notebook (e.g., `coding/leetcode-notes/02-two-pointers/02-two-pointers.ipynb`) and add two cells at the bottom:

1. **Markdown cell** (parsed by `build_index.py` and `sync_notion.py`):

   ```markdown
   ## LC 167 · Two Sum II · Medium

   - **Link:** https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
   - **Status:** Done
   - **Pattern:** two pointers (opposite ends)
   - **Complexity:** O(n) time, O(1) space

   **Problem:** <1–2 sentence summary in your own words>

   **Hints:**
   1. <gentle nudge>

   **Key logic:**
   - Optimal (Two Pointers): <2–3 sentence explanation — synced to Notion "Optimal Logic">

   **Pitfalls / follow-ups:**
   - <edge case or common bug>
   ```

   Valid `Status` values: `Done`, `Retry` (alias: `Redo`), `To do`, `Solved`.

2. **Code cell** (optimal method first, followed by any earlier draft, plus self-running assertions):

   ```python
   class Solution:
       def twoSum(self, numbers: list[int], target: int) -> list[int]:
           ...


   def test_two_sum_ii():
       sol = Solution()
       assert sol.twoSum([2, 7, 11, 15], 9) == [1, 2]


   test_two_sum_ii()
   print("LC 167 passed!")
   ```

3. **Verify & rebuild the index:**

   ```bash
   python scripts/test_notebooks.py         # runs all code cells in every pattern notebook
   python scripts/build_index.py            # updates coding/leetcode-notes/README.md
   python scripts/sync_notion.py --dry-run  # previews what will sync to Notion (no token needed)
   ```

- **New pattern:** Create `coding/leetcode-notes/<NN>-<pattern-name>/` with a `README.md` (from `templates/pattern_template.md`) and `<NN>-<pattern-name>.ipynb`.

---

## Run the tests

Zero external dependencies — runs every code cell across all 17 pattern notebooks:

```bash
python scripts/test_notebooks.py
```

---

## Notion sync

Track your progress in Notion automatically: every push to `main` that adds or updates a notebook in `coding/leetcode-notes/` updates your Notion database via a GitHub Action, matched by **LC #**. The repo syncs **Problem**, **Difficulty**, **Status** (`Done` / `Retry` / `To do`), **Pattern**, **Link**, **GitHub Code**, and **Optimal Logic**; your own columns (Confidence, Mistake log, Time taken, Week, Planned…) are never touched.

- **Preview locally (no token needed):** `python scripts/sync_notion.py --dry-run`
- **Pull status changes from Notion back into your notebooks:**
  ```bash
  python scripts/sync_notion.py --pull-status
  python scripts/build_index.py
  ```

**Set it up in your fork in ~10 minutes:** [Notion sync setup guide](guides/notion-sync-setup.md)

1. Fork the repo and enable Actions
2. Duplicate the [Notion tracker template](https://app.notion.com/p/sharing-with-jie/42a688b22c39801f99c2dc07e8d05bb5?v=9b3688b22c398292a2128832e4bfb7fb&source=copy_link) into your workspace
3. Create a Notion integration and share the database with it
4. Add the `NOTION_TOKEN` and `NOTION_DATABASE_ID` secrets
5. Run **Actions → Sync to Notion**

---

## Contributing

Bug fixes, cleaner solutions, new problems, and better resources are welcome—open an issue or pull request following the notebook cell format above.

## Disclaimer & credits

A personal study collection shared to help others. Assessment formats differ between companies and change over time. Problems are from [LeetCode](https://leetcode.com) and structure partly inspired by [SDE-Interview-and-Prep-Roadmap](https://github.com/aasthas2022/SDE-Interview-and-Prep-Roadmap).
