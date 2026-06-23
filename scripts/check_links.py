#!/usr/bin/env python3
"""Check that relative Markdown links inside this repo resolve to real files.

Only local (relative) links are checked. External `http(s)://`, `mailto:`,
and in-page `#anchor` links are skipped on purpose so CI never depends on the
network. No third-party dependencies.

Usage:
    python scripts/check_links.py [repo-root]

Exit code is 0 on success, 1 if any local link target is missing.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
SKIP_PREFIXES = ("http://", "https://", "mailto:", "#")


def check(root: Path) -> list[str]:
    errors: list[str] = []
    for md in root.rglob("*.md"):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8")
        for raw in LINK_RE.findall(text):
            target = raw.split("#", 1)[0].strip()
            if not target or target.startswith(SKIP_PREFIXES):
                continue
            resolved = (md.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"{md}: broken link -> {raw}")
    return errors


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(".")
    errors = check(root)
    if errors:
        print(f"FAIL: {len(errors)} broken local link(s):")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("OK: all local Markdown links resolve")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
