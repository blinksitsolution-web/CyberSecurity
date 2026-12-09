"""Load the Act 843 / ISO / SOC 2 crosswalk used by the checks."""

from pathlib import Path

import yaml

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = PACKAGE_ROOT.parent
DEFAULT_CROSSWALK = REPO_ROOT / "Project-09-Control-Crosswalk" / "crosswalk.yaml"

REQUIRED_PARAMETERS = (
    "minimum_password_length",
    "max_password_age_days",
    "password_reuse_prevention",
    "access_key_max_age_days",
    "required_approving_reviews",
)


def load_crosswalk(path: Path | None = None) -> dict:
    crosswalk_path = path or DEFAULT_CROSSWALK
    with crosswalk_path.open(encoding="utf-8") as handle:
        data = yaml.safe_load(handle)
    parameters = data.get("check_parameters") or {}
    missing = [name for name in REQUIRED_PARAMETERS if name not in parameters]
    if missing:
        raise ValueError(f"crosswalk is missing check_parameters: {', '.join(missing)}")
    checks = data.get("automated_checks") or []
    by_id = {}
    for check in checks:
        check_id = check["id"]
        if check_id in by_id:
            raise ValueError(f"duplicate automated check id {check_id}")
        for field in ("act843", "iso27001", "soc2"):
            if not check.get(field):
                raise ValueError(f"{check_id} has no {field} mapping")
        by_id[check_id] = check
    data["checks_by_id"] = by_id
    return data
