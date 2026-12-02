# Connect your fork to a Notion tracker

Every time you push a solved problem, a GitHub Action adds or updates it in your Notion database automatically. Setup takes about 10 minutes and is done once.

```
you push coding/leetcode-notes/**.py ──► GitHub Action ──► scripts/sync_notion.py ──► your Notion tracker
```

## 1. Fork the repo

Click **Fork** on GitHub. The workflow file (`.github/workflows/notion-sync.yml`) comes with it. In your fork, open the **Actions** tab and click **"I understand my workflows, go ahead and enable them"** if GitHub asks.

## 2. Get the tracker database in Notion

**Fastest: duplicate the ready-made template.**

1. Open the [Ctrl + Jie template page](https://sharing-with-jie.notion.site/Ctrl-Jie-425688b22c39801f8ec8fed4d4c87da2?source=copy_link).
2. Click **Duplicate** (top right) and choose your workspace.
3. In your copy, open **👩🏻‍💻 LeetCode Training Tracker** and add one property: **`GitHub Code`**, type **URL**. The sync writes the link to your solution there.

It already has every other column below, plus extra views (calendar by planned date, board grouped by pattern) and personal columns like Confidence, Mistake log and Time taken.

**Or build it yourself:** create a full-page database (`/database`) with these properties. Names and types must match exactly.

| Property | Type | Filled by |
|---|---|---|
| `Problem` | Title | sync |
| `LC #` | Number | sync (used to match rows, so never duplicate a number) |
| `Difficulty` | Select | sync: Easy / Medium / Hard |
| `Pattern` | Select | sync: from the folder name, e.g. `01-hash-map` → Hash Map |
| `Link` | URL | sync: LeetCode problem page |
| `GitHub Code` | URL | sync: your solution file |
| `Optimal Logic` | Text | sync: the "Optimal" line of the docstring's Key logic |
| `Status` | Status | sync sets **Done** when it is **To do**; it never overwrites other values |
| `Date done` | Date | sync fills today's date only if empty |

For both options: select options are created automatically the first time a value appears. For `Status`, keep Notion's default **To do** option and add a **Done** option; add more (e.g. *Retry*) if you like.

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
  updated LC 1 Two Sum
  created LC 49 Group Anagrams
Notion synced: 1 updated, 1 created.
```

## Adding problems so they sync

Copy [`templates/problem_template.py`](../templates/problem_template.py) into a pattern folder, e.g. `coding/leetcode-notes/03-sliding-window/0424_longest_repeating_character_replacement.py`. The sync reads the docstring header:

```python
"""
LC 424 - Longest Repeating Character Replacement - Medium
https://leetcode.com/problems/longest-repeating-character-replacement/
...
Key logic:
- Optimal (Sliding Window): <this line goes to "Optimal Logic">
"""
```

Check what will be sent, without a token: `python scripts/sync_notion.py --dry-run`

New pattern folders get a Pattern name automatically (`14-dynamic-programming` → *Dynamic Programming*). To choose the exact name, add it to `PATTERN_MAP` in `scripts/sync_notion.py`.

## Troubleshooting

| Error in the Action log | Fix |
|---|---|
| `KeyError: 'NOTION_TOKEN'` | Secret missing or misspelled (step 5) |
| `Notion API 401 … unauthorized` | Wrong token: copy it again into `NOTION_TOKEN` |
| `Notion API 404 … object_not_found` | Tracker not shared with the integration (step 4), or wrong `NOTION_DATABASE_ID` |
| `Notion API 400 … is not a property that exists` | A property name doesn't match step 2 (check spelling and capitals) |
| `Notion API 400 … expected to be …` | A property has the wrong type, e.g. `LC #` must be Number |
| `skip (no 'LC n - Title - Difficulty' header)` | Fix the first docstring line of that file |
| Action never runs | Enable workflows in the Actions tab (step 1); only pushes to `main` touching `coding/leetcode-notes/` trigger it |
