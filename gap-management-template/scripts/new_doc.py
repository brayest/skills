#!/usr/bin/env python3
"""Scaffold a new GAP management document folder.

Usage: python3 new_doc.py <target-folder> [--diagrams flow-and-status,matrix,lanes]  (timeline only with allow_dates)
Creates <target>/doc.json, <target>/body.html and <target>/diagrams/x<N>-<starter>.html from the skill templates.
Every placeholder is marked TODO; build.py refuses to build while any TODO remains.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
TEMPLATES = SKILL / "assets" / "templates"


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("usage: new_doc.py <target-folder> [--diagrams a,b,c]")
    target = Path(sys.argv[1]).resolve()
    if target.exists() and any(target.iterdir()):
        raise SystemExit(f"new_doc.py: {target} exists and is not empty — refusing to overwrite")
    starters = ["flow-and-status", "matrix", "lanes"]
    if "--diagrams" in sys.argv:
        starters = [s.strip() for s in sys.argv[sys.argv.index("--diagrams") + 1].split(",") if s.strip()]
    (target / "diagrams").mkdir(parents=True, exist_ok=True)
    shutil.copy(TEMPLATES / "doc.json", target / "doc.json")
    shutil.copy(TEMPLATES / "body.html", target / "body.html")
    for i, name in enumerate(starters, start=1):
        src = TEMPLATES / "diagrams" / f"{name}.html"
        if not src.is_file():
            raise SystemExit(f"new_doc.py: unknown diagram starter '{name}' "
                             f"(available: {', '.join(p.stem for p in (TEMPLATES / 'diagrams').glob('*.html'))})")
        shutil.copy(src, target / "diagrams" / f"x{i}-{name}.html")
    print(f"scaffolded {target}")
    print("next: fill doc.json, body.html and diagrams/*.html (no TODO left), then "
          f"python3 {SKILL / 'scripts' / 'build.py'} {target}")


if __name__ == "__main__":
    main()
