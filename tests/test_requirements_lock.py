"""CI installs a hash-locked set that covers the direct requirements."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _direct_names(text: str) -> list[str]:
    names = []
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        name = re.split(r"[<>=\[]", line, maxsplit=1)[0].strip().lower().replace("_", "-")
        names.append(name)
    return names


def test_lock_covers_direct_requirements_and_records_hashes():
    direct = _direct_names((ROOT / "requirements.txt").read_text(encoding="utf-8"))
    lock = (ROOT / "requirements.lock").read_text(encoding="utf-8").lower()
    assert direct
    for name in direct:
        assert f"\n{name}==" in f"\n{lock}"
    assert "--hash=sha256:" in lock
