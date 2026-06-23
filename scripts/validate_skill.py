#!/usr/bin/env python3
"""Self-contained validator for the ai-maintainer-copilot skill.

Checks the structural rules a Codex / agent skill must satisfy so the skill
can be validated in CI without any machine-specific tooling:

- SKILL.md exists and starts with YAML frontmatter.
- Frontmatter has a non-empty `name` and `description`.
- `name` matches the skill directory name and is kebab-case.
- `description` is within a sane length budget.
- Every `references/<file>` path mentioned in SKILL.md actually exists.

Usage:
    python scripts/validate_skill.py [path-to-skill-dir]

Exit code is 0 on success, 1 on any failure. No third-party dependencies.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

DEFAULT_SKILL_DIR = Path(".agents/skills/ai-maintainer-copilot")
MAX_DESCRIPTION = 1024
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(text: str) -> dict[str, str]:
    """Parse the minimal `key: value` YAML frontmatter at the top of a file."""
    if not text.startswith("---"):
        raise ValueError("SKILL.md must start with a '---' frontmatter block")
    end = text.find("\n---", 3)
    if end == -1:
        raise ValueError("SKILL.md frontmatter is not terminated by '---'")
    block = text[3:end].strip("\n")
    data: dict[str, str] = {}
    for line in block.splitlines():
        line = line.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def validate(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"

    if not skill_md.is_file():
        return [f"missing SKILL.md at {skill_md}"]

    text = skill_md.read_text(encoding="utf-8")
    try:
        fm = parse_frontmatter(text)
    except ValueError as exc:
        return [str(exc)]

    name = fm.get("name", "")
    description = fm.get("description", "")

    if not name:
        errors.append("frontmatter is missing `name`")
    elif not NAME_RE.match(name):
        errors.append(f"`name` must be kebab-case, got: {name!r}")
    elif name != skill_dir.name:
        errors.append(f"`name` ({name!r}) must match directory ({skill_dir.name!r})")

    if not description:
        errors.append("frontmatter is missing `description`")
    elif len(description) > MAX_DESCRIPTION:
        errors.append(
            f"`description` is {len(description)} chars (max {MAX_DESCRIPTION})"
        )

    for ref in re.findall(r"references/[A-Za-z0-9_./-]+\.md", text):
        if not (skill_dir / ref).is_file():
            errors.append(f"SKILL.md references missing file: {ref}")

    return errors


def main(argv: list[str]) -> int:
    skill_dir = Path(argv[1]) if len(argv) > 1 else DEFAULT_SKILL_DIR
    if not skill_dir.is_dir():
        print(f"FAIL: skill directory not found: {skill_dir}")
        return 1

    errors = validate(skill_dir)
    if errors:
        print(f"FAIL: {skill_dir} has {len(errors)} problem(s):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"OK: {skill_dir} passed validation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
