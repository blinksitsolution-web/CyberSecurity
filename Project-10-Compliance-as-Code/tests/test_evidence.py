from datetime import datetime, timezone

from compliance_checks.evidence import build_evidence, sha256_hex, verify_bundle
from compliance_checks.models import CheckResult

MAPPING = {
    "aws.iam.root_mfa": {
        "act843": ["ACT843-S28"],
        "iso27001": ["A.8.5"],
        "soc2": ["CC6.1"],
        "related_policy_controls": [],
    }
}


def test_hashes_cover_the_observation_and_the_bundle():
    result = CheckResult(
        check_id="aws.iam.root_mfa",
        title="Root account MFA is enabled",
        result="fail",
        statement="Account summary reports root MFA as not enabled.",
        observation={"AccountMFAEnabled": 0},
    )
    document = build_evidence(
        [result],
        generated_at="2026-12-09T12:00:00Z",
        scope={"mode": "unit"},
        mappings=MAPPING,
        generator="test",
    )
    verify_bundle(document)
    assert document["generated_at"] == "2026-12-09T12:00:00Z"
    assert document["checks"][0]["mapping"]["act843"] == ["ACT843-S28"]
    assert document["checks"][0]["observation_sha256"] == sha256_hex({"AccountMFAEnabled": 0})
    tampered = dict(document)
    tampered["checks"] = [dict(document["checks"][0])]
    tampered["checks"][0]["observation"] = {"AccountMFAEnabled": 1}
    try:
        verify_bundle(tampered)
    except ValueError as exc:
        assert "observation" in str(exc)
    else:
        raise AssertionError("tampered observation was accepted")


def test_timestamp_uses_utc():
    from compliance_checks.evidence import utc_timestamp

    stamp = utc_timestamp(datetime(2026, 12, 9, 15, 4, tzinfo=timezone.utc))
    assert stamp == "2026-12-09T15:04:00Z"
