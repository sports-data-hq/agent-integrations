#!/usr/bin/env python3
"""Write the badge endpoints in badges/*.json from the code, so README counts cannot drift.

    python3 scripts/badges.py          # rewrite badges/
    python3 scripts/badges.py --check  # exit 1 if badges/ is stale (CI)

The README points shields.io at the raw files on main, so the badges update when a merge changes the counts.
"""
import json
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPECS = runpy.run_path(str(ROOT / "packages/langchain-sportsdatahq/langchain_sportsdatahq/_specs.py"))["SPECS"]
EXAMPLES = len([p for p in (ROOT / "examples").iterdir() if p.is_dir()]) + len(list((ROOT / "packages").glob("*/examples/*.py")))


def badge(label, message):
    return {"schemaVersion": 1, "label": label, "message": str(message), "color": "1f5f4a"}


def build():
    return {
        "tools.json": badge("tools", sum(len(v) for v in SPECS.values())),
        "sports.json": badge("sports", len(SPECS)),
        "examples.json": badge("examples", EXAMPLES),
    }


if __name__ == "__main__":
    want = {name: json.dumps(b, indent=1) + "\n" for name, b in build().items()}
    out = ROOT / "badges"
    if "--check" in sys.argv:
        stale = [n for n, t in want.items() if not (out / n).exists() or (out / n).read_text() != t]
        if stale:
            sys.exit(f"stale badges: {', '.join(stale)} (run python3 scripts/badges.py)")
        print("badges are current")
    else:
        out.mkdir(exist_ok=True)
        for n, t in want.items():
            (out / n).write_text(t)
        print("wrote", ", ".join(want))
