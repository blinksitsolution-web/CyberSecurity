#!/usr/bin/env python3
"""Fail if a relative markdown link points at a missing file or anchor.

Uses the Python standard library only, so CI can run it without the packages
this portfolio used to install.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def _slug(heading: str) -> str:
    text = heading.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"\s+", "-", text)
    return text.strip("-")


def missing_links() -> list[str]:
    missing = []
    for path in ROOT.rglob("*.md"):
        if any(part.startswith(".") for part in path.relative_to(ROOT).parts):
            continue
        text = path.read_text(encoding="utf-8")
        headings = {
            _slug(match.group(1))
            for match in re.finditer(r"^#{1,6}\s+(.+)$", text, flags=re.MULTILINE)
        }
        for raw in LINK.findall(text):
            target = raw.strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            path_part, _, anchor = target.partition("#")
            if not path_part:
                if anchor and _slug(anchor) not in headings:
                    missing.append(f"{path}: missing anchor #{anchor}")
                continue
            resolved = (path.parent / path_part).resolve()
            if not resolved.exists():
                missing.append(f"{path}: missing {target}")
    return missing


def main() -> int:
    missing = missing_links()
    if missing:
        print("\n".join(missing), file=sys.stderr)
        return 1
    print(f"Relative markdown links resolve under {ROOT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
