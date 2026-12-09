"""The crosswalk stays internally consistent and does not reuse the wrong Act section."""

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "Project-09-Control-Crosswalk"))

from render_crosswalk import (  # noqa: E402
    CHECKS,
    MARKDOWN,
    OBLIGATIONS,
    POLICIES,
    load,
    render,
)

ISO_PATTERN_PREFIXES = ("A.5.", "A.6.", "A.7.", "A.8.")
SOC_PREFIXES = ("CC", "A1.", "C1.", "PI", "P")


def test_section_23_is_not_the_security_duty():
    data = load()
    by_id = {item["id"]: item for item in data["obligations"]}
    section_23 = by_id["ACT843-S23"]
    section_28 = by_id["ACT843-S28"]
    section_31 = by_id["ACT843-S31"]
    assert "purpose" in section_23["title"].lower()
    assert "security" not in section_23["title"].lower()
    assert section_23["automated_checks"] == []
    assert "security" in section_28["title"].lower() or "protect" in section_28["title"].lower()
    assert "aws.iam.root_mfa" in section_28["automated_checks"]
    assert "72" not in section_31["summary"]
    assert "does not set a 72-hour" in section_31["notes"]
    assert "reasonably practicable" in section_31["summary"].lower()
    assert "may appoint" in by_id["ACT843-S58"]["summary"].lower()


def test_references_resolve_and_files_match_yaml():
    data = load()
    iso = data["catalogues"]["iso27001_2022"]
    soc = data["catalogues"]["soc2_2017"]
    obligation_ids = {item["id"] for item in data["obligations"]}
    policy_ids = {item["id"] for item in data["policy_controls"]}
    check_ids = {item["id"] for item in data["automated_checks"]}
    assert len(obligation_ids) == len(data["obligations"])
    assert len(policy_ids) == len(data["policy_controls"])
    assert len(check_ids) == 15

    def check_iso(values):
        for value in values:
            assert value in iso, value
            assert value.startswith(ISO_PATTERN_PREFIXES)

    def check_soc(values):
        for value in values:
            assert value in soc, value
            assert value.startswith(SOC_PREFIXES)

    for item in data["obligations"] + data["policy_controls"] + data["automated_checks"]:
        check_iso(item["iso27001"])
        check_soc(item["soc2"])
        for act_id in item.get("act843", []):
            assert act_id in obligation_ids
    for item in data["automated_checks"]:
        for policy_id in item.get("related_policy_controls") or []:
            assert policy_id in policy_ids
        for act_id in item["act843"]:
            assert act_id in obligation_ids
    for item in data["obligations"]:
        for check_id in item.get("automated_checks") or []:
            assert check_id in check_ids

    rendered = render(data)
    markdown = MARKDOWN.read_text(encoding="utf-8")
    assert markdown == rendered["markdown"]
    for item in data["obligations"]:
        assert item["id"] in markdown
    with OBLIGATIONS.open(encoding="utf-8", newline="") as handle:
        ids = [row["id"] for row in csv.DictReader(handle)]
    assert ids == [row["id"] for row in rendered["obligations"]]
    with POLICIES.open(encoding="utf-8", newline="") as handle:
        ids = [row["id"] for row in csv.DictReader(handle)]
    assert ids == [row["id"] for row in rendered["policies"]]
    with CHECKS.open(encoding="utf-8", newline="") as handle:
        ids = [row["id"] for row in csv.DictReader(handle)]
    assert ids == [row["id"] for row in rendered["checks"]]
