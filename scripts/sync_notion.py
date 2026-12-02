"""
Zero-dependency Notion upsert sync matching your exact original Notion columns.
Updates existing Notion rows by LC # (preserving manual logs) or creates missing ones.
"""
import json
import os
import pathlib
import re
import urllib.request

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
matches = list(REPO_ROOT.rglob("01-*"))
CODING_ROOT = matches[0].parent if matches else (REPO_ROOT / "coding" / "leetcode-notes")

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
}

TIME_LIMITS = {"Easy": 15, "Medium": 25, "Hard": 40}


def notion_api(method: str, path: str, token: str, payload: dict | None = None) -> dict:
    req = urllib.request.Request(
        f"https://api.notion.com/v1{path}",
        data=json.dumps(payload).encode("utf-8") if payload is not None else None,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Notion-Version": "2022-06-28",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode("utf-8"))


def extract_optimal_logic(text: str) -> str:
    m = re.search(
        r"Key logic:\s*\n\s*[-*]\s*Optimal(?:\s*\([^)]+\))?:\s*(.+?)(?=\n\s*[-*]|\n\s*Pitfalls|\n\"\"\")",
        text,
        re.DOTALL,
    )
    return " ".join(line.strip() for line in m.group(1).splitlines()) if m else ""


def scan_repo() -> list[dict]:
    items = []
    for folder in sorted(p for p in CODING_ROOT.iterdir() if p.is_dir() and p.name[:2].isdigit()):
        readme = folder / "README.md"
        if not readme.exists():
            continue
        first_line = readme.read_text(encoding="utf-8").splitlines()[0].lstrip("# ")
        fallback_title = first_line.split(" · ", 1)[1] if " · " in first_line else first_line

        for f in sorted(folder.glob("[0-9]*.py")):
            text = f.read_text(encoding="utf-8")
            m = re.search(r"LC (\d+)\s*[·-]\s*(.+?)\s*[·-]\s*(Easy|Medium|Hard)", text)
            if not m:
                continue
            url_m = re.search(r"(https://leetcode\.com/problems/[^\s]+)", text)
            diff = m.group(3).strip()
            items.append({
                "lc": int(m.group(1)),
                "title": m.group(2).strip(),
                "difficulty": diff,
                "pattern": PATTERN_MAP.get(folder.name, fallback_title),
                "limit": TIME_LIMITS.get(diff, 25),
                "link": url_m.group(1) if url_m else "",
                "optimal_logic": extract_optimal_logic(text),
            })
    return sorted(items, key=lambda x: x["lc"])


def main() -> None:
    token = os.environ["NOTION_TOKEN"]
    db_id = os.environ["NOTION_DATABASE_ID"]

    # Index existing Notion rows by LC #
    existing, cursor = {}, None
    while True:
        body = {"start_cursor": cursor} if cursor else {}
        res = notion_api("POST", f"/databases/{db_id}/query", token, body)
        for page in res.get("results", []):
            lc = page["properties"].get("LC #", {}).get("number")
            if lc is not None:
                existing[int(lc)] = page
        if not res.get("has_more"):
            break
        cursor = res.get("next_cursor")

    updated = created = 0
    for prob in scan_repo():
        page = existing.get(prob["lc"])
        props = {
            "Problem": {"title": [{"text": {"content": prob["title"]}}]},
            "LC #": {"number": prob["lc"]},
            "Difficulty": {"select": {"name": prob["difficulty"]}},
            "Pattern": {"select": {"name": prob["pattern"]}},
            "Limit (min)": {"number": prob["limit"]},
            "Optimal Logic": {
                "rich_text": [{"text": {"content": prob["optimal_logic"][:2000]}}]
                if prob["optimal_logic"] else []
            },
        }
        if prob["link"]:
            props["Link"] = {"url": prob["link"]}

        if page:
            status_obj = page["properties"].get("Status", {}).get("status")
            current_status = status_obj.get("name") if status_obj else None
            if current_status in (None, "To do", "To Do"):
                props["Status"] = {"status": {"name": "Done"}}
            notion_api("PATCH", f"/pages/{page['id']}", token, {"properties": props})
            updated += 1
        else:
            props["Status"] = {"status": {"name": "Done"}}
            notion_api("POST", "/pages", token, {"parent": {"database_id": db_id}, "properties": props})
            created += 1

    print(f"Notion synced: {updated} updated, {created} created.")


if __name__ == "__main__":
    main()