"""Run the checks and attach the crosswalk to the evidence bundle."""

from datetime import datetime, timezone

from moto import mock_aws

from compliance_checks import __version__
from compliance_checks.aws_checks import run_aws_checks
from compliance_checks.evidence import build_evidence, utc_timestamp
from compliance_checks.fixtures import (
    GAP_GITHUB,
    ILLUSTRATION_GITHUB,
    ILLUSTRATION_OVERLAY,
    SummaryOverlay,
    build_gap_account,
    build_illustration_account,
)
from compliance_checks.github_checks import run_github_checks
from compliance_checks.mapping import load_crosswalk

CHECK_IDS = (
    "aws.iam.root_mfa",
    "aws.iam.root_access_keys",
    "aws.iam.password_policy",
    "aws.iam.console_user_mfa",
    "aws.iam.access_key_age",
    "aws.iam.no_direct_administrator_access",
    "aws.s3.account_public_access_block",
    "aws.s3.bucket_public_access_block",
    "aws.s3.default_encryption",
    "aws.cloudtrail.multi_region_logging",
    "aws.cloudtrail.log_file_validation",
    "aws.ec2.no_unrestricted_ssh",
    "aws.ec2.ebs_encryption_by_default",
    "github.branch.protection",
    "github.branch.required_reviews",
)

SUMMARY_CHECKS = {"aws.iam.root_mfa", "aws.iam.root_access_keys"}


def _apply_overlay(results, overlay: dict | None) -> None:
    if not overlay:
        return
    for result in results:
        if result.check_id in SUMMARY_CHECKS:
            result.observation = dict(result.observation)
            result.observation["account_summary_overlay"] = dict(overlay)


def run_profile(profile: str, *, generated_at: datetime | None = None) -> dict:
    """Run ``illustration`` or ``gaps`` and return an evidence document.

    Both profiles use a synthetic account. ``illustration`` also overlays
    the root account-summary fields that the simulator cannot change, and
    says so in ``scope`` and on those two observations.
    """
    if profile not in {"illustration", "gaps"}:
        raise ValueError("profile must be 'illustration' or 'gaps'")
    crosswalk = load_crosswalk()
    parameters = crosswalk["check_parameters"]
    missing = [check_id for check_id in CHECK_IDS if check_id not in crosswalk["checks_by_id"]]
    extra = [check_id for check_id in crosswalk["checks_by_id"] if check_id not in CHECK_IDS]
    if missing or extra:
        raise ValueError(f"check ids do not match the crosswalk: missing={missing} extra={extra}")
    moment = generated_at or datetime.now(timezone.utc)
    with mock_aws():
        return _run_inside_simulator(
            profile,
            parameters=parameters,
            mappings=crosswalk["checks_by_id"],
            moment=moment,
        )


def _run_inside_simulator(profile: str, *, parameters: dict, mappings: dict, moment: datetime) -> dict:
    if profile == "illustration":
        aws = build_illustration_account()
        iam = SummaryOverlay(aws.client("iam"), ILLUSTRATION_OVERLAY)
        # Rebuild a session-like namespace: run_aws_checks asks the session
        # for several clients. Wrap only IAM by a thin session proxy.
        aws_session = _IamProxy(aws, iam)
        protection = ILLUSTRATION_GITHUB
        overlay = dict(ILLUSTRATION_OVERLAY)
        scope = {
            "mode": "illustration",
            "account": "synthetic",
            "disclaimer": (
                "Synthetic account. AccountMFAEnabled and AccountAccessKeysPresent "
                "were overlaid because the simulator cannot change those root fields. "
                "This file is not evidence from an AWS account or a customer."
            ),
            "account_summary_overlay": overlay,
            "github_repository": "sikastack/billing",
            "github_branch": "main",
        }
    else:
        aws_session = build_gap_account()
        protection = GAP_GITHUB
        overlay = None
        scope = {
            "mode": "synthetic-gaps",
            "account": "synthetic",
            "disclaimer": (
                "Synthetic account built to match the SikaStack Ltd training scenario. "
                "Not a customer account. A pass on root access keys only means the "
                "simulator reported AccountAccessKeysPresent as 0."
            ),
            "github_repository": "sikastack/billing",
            "github_branch": "main",
        }
    results = run_aws_checks(aws_session, parameters, now=moment)
    _apply_overlay(results, overlay)
    results.extend(
        run_github_checks(
            protection,
            parameters,
            repo=scope["github_repository"],
            branch=scope["github_branch"],
        )
    )
    by_id = {result.check_id: result for result in results}
    ordered = [by_id[check_id] for check_id in CHECK_IDS]
    return build_evidence(
        ordered,
        generated_at=utc_timestamp(moment),
        scope=scope,
        mappings=mappings,
        generator=f"compliance_checks {__version__}",
    )


class _IamProxy:
    """Session stand-in that returns an overlaid IAM client."""

    def __init__(self, real_session, iam_client):
        self._session = real_session
        self._iam = iam_client

    def client(self, name: str):
        if name == "iam":
            return self._iam
        return self._session.client(name)
