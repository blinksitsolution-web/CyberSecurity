"""AWS checks against moto, plus the root-summary cases moto cannot represent."""

from datetime import datetime, timedelta, timezone

import boto3
from botocore.exceptions import ClientError
from moto import mock_aws

from compliance_checks.aws_checks import (
    check_access_key_age,
    check_account_public_access_block,
    check_bucket_encryption,
    check_bucket_public_access_block,
    check_cloudtrail_logging,
    check_cloudtrail_validation,
    check_console_mfa,
    check_ebs_encryption,
    check_no_administrator_access,
    check_password_policy,
    check_root_access_keys,
    check_root_mfa,
    check_unrestricted_ssh,
)
from compliance_checks.fixtures import build_gap_account, build_illustration_account

PARAMS = {
    "minimum_password_length": 14,
    "max_password_age_days": 90,
    "password_reuse_prevention": 24,
    "access_key_max_age_days": 90,
}


class _Summary:
    def __init__(self, values):
        self.values = values

    def get_account_summary(self):
        return {"SummaryMap": dict(self.values)}


def test_root_summary_decisions_are_explicit():
    assert check_root_mfa(_Summary({"AccountMFAEnabled": 1})).result == "pass"
    assert check_root_mfa(_Summary({"AccountMFAEnabled": 0})).result == "fail"
    assert check_root_access_keys(_Summary({"AccountAccessKeysPresent": 0})).result == "pass"
    assert check_root_access_keys(_Summary({"AccountAccessKeysPresent": 1})).result == "fail"
    assert check_root_mfa(_Summary({})).result == "error"


@mock_aws
def test_illustration_account_passes_the_checks_moto_can_model():
    session = build_illustration_account()
    iam = session.client("iam")
    assert check_password_policy(iam, PARAMS).result == "pass"
    assert check_console_mfa(iam).result == "pass"
    assert check_access_key_age(iam, PARAMS).result == "pass"
    assert check_no_administrator_access(iam).result == "pass"
    assert check_account_public_access_block(session).result == "pass"
    assert check_bucket_public_access_block(session.client("s3")).result == "pass"
    assert check_bucket_encryption(session.client("s3")).result == "pass"
    assert check_cloudtrail_logging(session.client("cloudtrail")).result == "pass"
    assert check_cloudtrail_validation(session.client("cloudtrail")).result == "pass"
    assert check_unrestricted_ssh(session.client("ec2")).result == "pass"
    assert check_ebs_encryption(session.client("ec2")).result == "pass"
    # The simulator leaves root MFA off. The illustration profile discloses an overlay.
    assert check_root_mfa(iam).result == "fail"
    assert check_root_access_keys(iam).result == "pass"


@mock_aws
def test_gap_account_matches_the_sikastack_assumptions():
    session = build_gap_account()
    iam = session.client("iam")
    assert check_password_policy(iam, PARAMS).result == "fail"
    console = check_console_mfa(iam)
    assert console.result == "fail"
    assert "finance-admin" in console.observation["console_users_without_mfa"]
    assert "deploy" not in console.observation["console_users_without_mfa"]
    age = check_access_key_age(iam, PARAMS)
    assert age.result == "fail"
    assert check_no_administrator_access(iam).result == "fail"
    assert check_account_public_access_block(session).result == "fail"
    assert check_bucket_public_access_block(session.client("s3")).result == "fail"
    assert check_bucket_encryption(session.client("s3")).result == "fail"
    assert check_cloudtrail_logging(session.client("cloudtrail")).result == "fail"
    assert check_cloudtrail_validation(session.client("cloudtrail")).result == "fail"
    assert check_unrestricted_ssh(session.client("ec2")).result == "fail"
    assert check_ebs_encryption(session.client("ec2")).result == "fail"


@mock_aws
def test_short_password_policy_and_inactive_old_key():
    iam = boto3.client("iam", region_name="us-east-1")
    iam.update_account_password_policy(
        MinimumPasswordLength=8,
        RequireSymbols=True,
        RequireNumbers=True,
        RequireUppercaseCharacters=True,
        RequireLowercaseCharacters=True,
        MaxPasswordAge=90,
        PasswordReusePrevention=24,
    )
    assert check_password_policy(iam, PARAMS).result == "fail"
    iam.create_user(UserName="old")
    key = iam.create_access_key(UserName="old")["AccessKey"]
    iam.update_access_key(UserName="old", AccessKeyId=key["AccessKeyId"], Status="Inactive")
    from moto.iam.models import iam_backends

    stored = iam_backends["123456789012"]["aws"].users["old"].access_keys[0]
    stored.create_date = datetime.now(timezone.utc) - timedelta(days=400)
    result = check_access_key_age(iam, PARAMS)
    assert result.result == "pass"
    assert result.observation["keys"][0]["status"] == "Inactive"


@mock_aws
def test_administrator_through_a_group_fails():
    iam = boto3.client("iam", region_name="us-east-1")
    iam.create_user(UserName="member")
    iam.create_group(GroupName="admins")
    iam.add_user_to_group(GroupName="admins", UserName="member")
    policy = iam.create_policy(
        PolicyName="AdministratorAccess",
        PolicyDocument='{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":"*","Resource":"*"}]}',
    )
    iam.attach_group_policy(GroupName="admins", PolicyArn=policy["Policy"]["Arn"])
    result = check_no_administrator_access(iam)
    assert result.result == "fail"
    assert result.observation["matches"][0]["via"] == "group"


@mock_aws
def test_access_denied_is_an_error_not_a_failure():
    class Denied:
        def get_account_password_policy(self):
            raise ClientError(
                {"Error": {"Code": "AccessDenied", "Message": "no"}},
                "GetAccountPasswordPolicy",
            )

    result = check_password_policy(Denied(), PARAMS)
    assert result.result == "error"
    assert result.observation["error_code"] == "AccessDenied"
