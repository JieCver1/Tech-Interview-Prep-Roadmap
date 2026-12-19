"""
Execute all code cells in every pattern notebook under coding/leetcode-notes/.
Run: python scripts/test_notebooks.py
Zero dependencies.
"""
import json
import os
import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
CODING_ROOT = REPO_ROOT / "coding" / "leetcode-notes"


def main() -> None:
    orig_cwd = pathlib.Path.cwd()
    notebooks = sorted(CODING_ROOT.glob("[0-9]*/*.ipynb"))
    total_cells = 0
    failures = []

    for nb_path in notebooks:
        nb = json.loads(nb_path.read_text(encoding="utf-8"))
        ns: dict = {"__name__": "__main__"}
        os.chdir(nb_path.parent)
        try:
            for idx, cell in enumerate(nb.get("cells", [])):
                if cell.get("cell_type") != "code":
                    continue
                src = "".join(cell.get("source", []))
                if not src.strip():
                    continue
                total_cells += 1
                try:
                    exec(compile(src, f"{nb_path.name}#cell{idx}", "exec"), ns)
                except Exception as exc:
                    failures.append((nb_path.relative_to(REPO_ROOT), idx, f"{type(exc).__name__}: {exc}"))
        finally:
            os.chdir(orig_cwd)

    if failures:
        print(f"\nFAILED ({len(failures)}/{total_cells} code cells across {len(notebooks)} notebooks):")
        for rel, idx, err in failures:
            print(f"  {rel} [cell {idx}]: {err}")
        sys.exit(1)

    print(f"\nOK: {total_cells} code cells across {len(notebooks)} notebooks passed.")


if __name__ == "__main__":
    main()
