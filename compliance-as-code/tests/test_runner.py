import json
from pathlib import Path

from compliance_checks.evidence import verify_bundle
from compliance_checks.runner import CHECK_IDS, run_profile

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def test_profiles_are_labelled_and_hash_clean():
    illustration = run_profile("illustration")
    gaps = run_profile("gaps")
    verify_bundle(illustration)
    verify_bundle(gaps)
    assert [item["check_id"] for item in illustration["checks"]] == list(CHECK_IDS)
    assert all(item["result"] == "pass" for item in illustration["checks"])
    assert illustration["scope"]["mode"] == "illustration"
    assert illustration["scope"]["account_summary_overlay"]["AccountMFAEnabled"] == 1
    root = next(item for item in illustration["checks"] if item["check_id"] == "aws.iam.root_mfa")
    assert root["observation"]["account_summary_overlay"]["AccountMFAEnabled"] == 1
    assert "not evidence" in illustration["scope"]["disclaimer"]
    by_id = {item["check_id"]: item["result"] for item in gaps["checks"]}
    assert by_id["aws.iam.root_access_keys"] == "pass"
    assert by_id["aws.iam.root_mfa"] == "fail"
    failures = [key for key, value in by_id.items() if value == "fail"]
    assert len(failures) == 14
    assert gaps["scope"]["mode"] == "synthetic-gaps"
    assert "SikaStack" in gaps["scope"]["disclaimer"]
    assert gaps["checks"][0]["mapping"]["act843"] == ["ACT843-S28"]


def test_committed_examples_still_hash():
    illustration = json.loads((EXAMPLES / "illustration-evidence.json").read_text(encoding="utf-8"))
    gaps = json.loads((EXAMPLES / "sikastack-scenario-evidence.json").read_text(encoding="utf-8"))
    verify_bundle(illustration)
    verify_bundle(gaps)
    assert sum(item["result"] == "pass" for item in illustration["checks"]) == 15
    assert sum(item["result"] == "fail" for item in gaps["checks"]) == 14
    assert gaps["scope"]["mode"] == "synthetic-gaps"
