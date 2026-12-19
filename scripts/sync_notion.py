"""
Sync the LeetCode problems in this repo to the Notion "LeetCode Training Tracker".

Scans every per-pattern notebook `coding/leetcode-notes/<NN-pattern>/*.ipynb` (plus any
legacy `<NNNN_title>.py` files if present) and upserts one Notion row per problem,
matched by "LC #":
  - repo-owned columns are overwritten: Problem, LC #, Difficulty, Pattern, Link, GitHub Code, Optimal Logic
  - Status "To do" -> "Done" (Retry / Solved / Done are left as you set them)
  - Date done is filled with today only if it is empty
  - your manual columns (Confidence, Mistake log, Time taken, Week, Planned) are never touched

Env: NOTION_TOKEN, NOTION_DATABASE_ID, optional GITHUB_REPOSITORY / GITHUB_REF_NAME (set by GitHub Actions).
Usage: python scripts/sync_notion.py [--dry-run]     (dry run needs no token)
Zero dependencies.
"""
import datetime
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
CODING_ROOT = REPO_ROOT / "coding" / "leetcode-notes"
REPO = os.environ.get("GITHUB_REPOSITORY", "JieCver1/Tech-Interview-Prep-Roadmap")
BRANCH = os.environ.get("GITHUB_REF_NAME", "main")

PATTERN_MAP = {
    "01-hash-map": "Hash Map",
    "02-two-pointers": "Two Pointers",
    "03-sliding-window": "Sliding Window",
    "04-prefix-sum": "Prefix Sum",
    "05-stack": "Stack",
    "06-linked-list": "Linked List",
    "07-intervals": "Intervals & Greedy",
    "08-binary-search": "Binary Search",
    "09-heap": "Heap",
    "10-trees": "Trees",
    "11-graphs": "Graphs",
    "12-design": "Matrix & Design",
    "13-strings": "Strings & Regex",
    "14-dynamic-prog": "Dynamic Programming",
    "14-dynamic-programming": "Dynamic Programming",
    "15-sql": "SQL",
}

HEADER_MD = re.compile(r"^#{1,3}\s+LC\s+(\d+)\s*[·-]\s*(.+?)\s*[·-]\s*(Easy|Medium|Hard)\b", re.M)
HEADER_PY = re.compile(r"LC\s+(\d+)\s*[·-]\s*(.+?)\s*[·-]\s*(Easy|Medium|Hard)\b")
LINK = re.compile(r"https://leetcode\.com/problems/[\w-]+/?")
KEY_LOGIC = re.compile(
    r"(?:\*\*Key logic:\*\*|###\s*Key logic|Key logic:)\s*\n(.+?)(?=\n\s*\n\*\*|\n\s*\n|\n###|\"\"\"|\Z)",
    re.S,
)
OPTIMAL = re.compile(r"^\s*[-*]\s*Optimal[^:\n]*:\s*(.+?)(?=\n\s*[-*]\s|\Z)", re.S | re.M)


def optimal_logic(text: str) -> str:
    """The '- Optimal (...):' bullet of the Key logic section, or the whole section if there is no such bullet."""
    sec = KEY_LOGIC.search(text)
    if not sec:
        return ""
    opt = OPTIMAL.search(sec.group(1))
    return " ".join((opt or sec).group(1).split())[:2000]


def scan_repo() -> list[dict]:
    items = []
    seen_lc: set[int] = set()

    for folder in sorted(p for p in CODING_ROOT.iterdir() if p.is_dir() and p.name[:2].isdigit()):
        pattern = PATTERN_MAP.get(folder.name) or folder.name[3:].replace("-", " ").title()

        # 1. Scan per-pattern Jupyter notebooks
        for nb_path in sorted(folder.glob("*.ipynb")):
            nb = json.loads(nb_path.read_text(encoding="utf-8"))
            rel = urllib.parse.quote(nb_path.relative_to(REPO_ROOT).as_posix())
            github_url = f"https://github.com/{REPO}/blob/{BRANCH}/{rel}"

            for cell in nb.get("cells", []):
                if cell.get("cell_type") != "markdown":
                    continue
                text = "".join(cell.get("source", []))
                m = HEADER_MD.search(text)
                if not m:
                    continue
                lc = int(m.group(1))
                seen_lc.add(lc)
                link = LINK.search(text)
                items.append({
                    "lc": lc,
                    "title": m.group(2).strip(),
                    "difficulty": m.group(3),
                    "pattern": pattern,
                    "link": link.group(0) if link else None,
                    "github": github_url,
                    "optimal": optimal_logic(text),
                })

        # 2. Fallback: legacy [0-9]*.py files if any still exist
        for f in sorted(folder.glob("[0-9]*.py")):
            text = f.read_text(encoding="utf-8")
            m = HEADER_PY.search(text)
            if not m:
                print(f"  skip (no 'LC n - Title - Difficulty' header): {f.relative_to(REPO_ROOT)}")
                continue
            lc = int(m.group(1))
            if lc in seen_lc:
                continue
            link = LINK.search(text)
            rel = urllib.parse.quote(f.relative_to(REPO_ROOT).as_posix())
            items.append({
                "lc": lc,
                "title": m.group(2).strip(),
                "difficulty": m.group(3),
                "pattern": pattern,
                "link": link.group(0) if link else None,
                "github": f"https://github.com/{REPO}/blob/{BRANCH}/{rel}",
                "optimal": optimal_logic(text),
            })

    return sorted(items, key=lambda x: x["lc"])


def notion(method: str, path: str, payload: dict | None = None) -> dict:
    req = urllib.request.Request(
        f"https://api.notion.com/v1{path}",
        data=json.dumps(payload).encode() if payload is not None else None,
        method=method,
        headers={
            "Authorization": f"Bearer {os.environ['NOTION_TOKEN']}",
            "Notion-Version": "2022-06-28",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"Notion API {e.code} on {method} {path}: {e.read().decode()}")


def existing_rows(db_id: str) -> dict[int, dict]:
    rows, cursor = {}, None
    while True:
        res = notion("POST", f"/databases/{db_id}/query", {"start_cursor": cursor} if cursor else {})
        for page in res["results"]:
            lc = page["properties"].get("LC #", {}).get("number")
            if lc is not None:
                rows[int(lc)] = page
        if not res.get("has_more"):
            return rows
        cursor = res["next_cursor"]


def properties(p: dict) -> dict:
    props = {
        "Problem": {"title": [{"text": {"content": p["title"]}}]},
        "LC #": {"number": p["lc"]},
        "Difficulty": {"select": {"name": p["difficulty"]}},
        "Pattern": {"select": {"name": p["pattern"]}},
        "GitHub Code": {"url": p["github"]},
        "Optimal Logic": {"rich_text": [{"text": {"content": p["optimal"]}}] if p["optimal"] else []},
    }
    if p["link"]:
        props["Link"] = {"url": p["link"]}
    return props


def main() -> None:
    problems = scan_repo()
    if "--dry-run" in sys.argv:
        for p in problems:
            print(f"LC {p['lc']:>4} | {p['difficulty']:<6} | {p['pattern']:<19} | {p['title']}"
                  f" | optimal: {'yes' if p['optimal'] else 'MISSING'}")
        print(f"{len(problems)} problems found (dry run, nothing sent).")
        return

    db_id = os.environ["NOTION_DATABASE_ID"]
    rows = existing_rows(db_id)
    today = datetime.date.today().isoformat()
    created = updated = 0
    for p in problems:
        props = properties(p)
        page = rows.get(p["lc"])
        status = ((page or {}).get("properties", {}).get("Status", {}).get("status") or {}).get("name")
        if status in (None, "To do"):
            props["Status"] = {"status": {"name": "Done"}}
        if not ((page or {}).get("properties", {}).get("Date done", {}).get("date")):
            props["Date done"] = {"date": {"start": today}}
        if page:
            notion("PATCH", f"/pages/{page['id']}", {"properties": props})
            updated += 1
        else:
            notion("POST", "/pages", {"parent": {"database_id": db_id}, "properties": props})
            created += 1
        print(f"  {'updated' if page else 'created'} LC {p['lc']} {p['title']}")
    print(f"Notion synced: {updated} updated, {created} created.")


if __name__ == "__main__":
    main()
