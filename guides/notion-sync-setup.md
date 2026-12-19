# Connect your fork to a Notion tracker

Every time you push a solved problem in a pattern notebook, a GitHub Action adds or updates it in your Notion database automatically. Setup takes about 10 minutes and is done once.

```
you push coding/leetcode-notes/**/*.ipynb ──► GitHub Action ──► scripts/sync_notion.py ──► your Notion tracker
```

## 1. Fork the repo

Click **Fork** on GitHub. The workflow file (`.github/workflows/notion-sync.yml`) comes with it. In your fork, open the **Actions** tab and click **"I understand my workflows, go ahead and enable them"** if GitHub asks.

## 2. Get the tracker database in Notion

**Fastest: duplicate the ready-made template.**

1. Open the [👩🏻‍💻 LeetCode Training Tracker template](https://app.notion.com/p/sharing-with-jie/42a688b22c39801f99c2dc07e8d05bb5?v=9b3688b22c398292a2128832e4bfb7fb&source=copy_link).
2. Click **Duplicate** (top right) and choose your workspace.

It already has every column below, plus extra views (calendar by planned date, board grouped by pattern) and personal columns like Confidence, Mistake log and Time taken.

**Or build it yourself:** create a full-page database (`/database`) with these properties. Names and types must match exactly.

| Property | Type | Filled by |
|---|---|---|
| `Problem` | Title | sync |
| `LC #` | Number | sync (used to match rows, so never duplicate a number) |
| `Difficulty` | Select | sync: Easy / Medium / Hard |
| `Pattern` | Select | sync: from the folder name, e.g. `01-hash-map` → Hash Map |
| `Link` | URL | sync: LeetCode problem page |
| `GitHub Code` | URL | sync: the pattern `.ipynb` notebook on GitHub |
| `Optimal Logic` | Text | sync: the "Optimal" bullet of the problem cell's **Key logic** section |
| `Status` | Status | sync: reads `- **Status:** Done \| Retry \| To do` from the notebook (`Redo` maps to `Retry`); if omitted, sets **Done** when Notion is **To do** |
| `Date done` | Date | sync fills today's date only if empty |

For both options: select options are created automatically the first time a value appears. For `Status`, keep Notion's **To do**, **Retry**, and **Done** options.

Add any personal columns you want (Confidence, Mistake log, Time taken, Week…). The sync never touches columns it doesn't know.

> Already have problems in the tracker? Fill their `LC #` and the sync will update those rows instead of creating duplicates.

## 3. Create a Notion integration

1. Go to [notion.so/profile/integrations](https://www.notion.so/profile/integrations) → **New integration** (or **New connection**).
2. Name it (e.g. *GitHub LeetCode Sync*), pick your workspace, type **Internal** / **API token**, and create it.
3. Keep the page open: you'll copy its **API token** in step 5. Treat it like a password and never commit it.

## 4. Share the tracker with the integration ⚠️

This is the step most people miss: an integration can only see pages you share with it.

Open your tracker as a full page → **`•••`** (top right) → **Connections** → search for your integration → **Confirm**.

## 5. Add two secrets to your fork

In your fork: **Settings → Secrets and variables → Actions → New repository secret**.

| Name | Value |
|---|---|
| `NOTION_TOKEN` | the API token from step 3 |
| `NOTION_DATABASE_ID` | the 32-character ID in your tracker's URL (see below) |

**Finding the database ID:** open the tracker as a full page and copy its link. The ID is the 32 characters before `?v=`:

```
https://www.notion.so/myworkspace/425688b22c39818d800bfd84ed4d0986?v=...
                                  └──────────── database ID ──────┘
```

Use **Secrets** (not Variables), and type both names exactly in capitals.

## 6. Run it

**Actions → Sync to Notion → Run workflow.** After this first run it triggers by itself on every push to `main` that changes `coding/leetcode-notes/`.

A successful log ends with:

```
  updated LC 1 Two Sum [Done]
  created LC 49 Group Anagrams [Done]
Notion synced: 1 updated, 1 created.
```

## Adding problems so they sync

Open the pattern notebook (e.g., `coding/leetcode-notes/03-sliding-window/03-sliding-window.ipynb`) and add a **Markdown cell** followed by a **Code cell**. The sync reads the Markdown cell:

```markdown
## LC 424 · Longest Repeating Character Replacement · Medium

- **Link:** https://leetcode.com/problems/longest-repeating-character-replacement/
- **Status:** Retry
- **Pattern:** sliding window
- **Complexity:** O(n) time, O(1) space

**Key logic:**
- Optimal (Sliding Window): <this line goes to "Optimal Logic">
```

- **Status values:** `Done`, `Retry` (alias: `Redo`), `To do`, `Solved`.
- **Preview locally (no token needed):** `python scripts/sync_notion.py --dry-run`
- **Pull live statuses from Notion into your notebooks:**
  ```bash
  python scripts/sync_notion.py --pull-status
  python scripts/build_index.py
  ```

New pattern folders get a Pattern name automatically (`14-dynamic-prog` → *Dynamic Programming*). To choose the exact name, add it to `PATTERN_MAP` in `scripts/sync_notion.py`.

## Troubleshooting

| Error in the Action log | Fix |
|---|---|
| `KeyError: 'NOTION_TOKEN'` | Secret missing or misspelled (step 5) |
| `Notion API 401 … unauthorized` | Wrong token: copy it again into `NOTION_TOKEN` |
| `Notion API 404 … object_not_found` | Tracker not shared with the integration (step 4), or wrong `NOTION_DATABASE_ID` |
| `Notion API 400 … is not a property that exists` | A property name doesn't match step 2 (check spelling and capitals) |
| `Notion API 400 … expected to be …` | A property has the wrong type, e.g. `LC #` must be Number |
| Problem not showing up in `--dry-run` | Make sure the Markdown cell starts with `## LC <number> · <Title> · <Easy\|Medium\|Hard>` |
| Action never runs | Enable workflows in the Actions tab (step 1); only pushes to `main` touching `coding/leetcode-notes/` trigger it |
