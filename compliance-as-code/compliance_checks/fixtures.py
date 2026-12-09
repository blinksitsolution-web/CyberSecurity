"""Synthetic AWS accounts and GitHub protection documents.

These fixtures exist so the checks can be demonstrated without credentials.
They are not customer environments.
"""

import json
import os
from datetime import datetime, timedelta, timezone

import boto3

from compliance_checks.github_checks import PROTECTED_BRANCH

ACCOUNT_ID = "123456789012"
REGION = "us-east-1"
_PUBLIC_ACCESS_BLOCK = {
    "BlockPublicAcls": True,
    "IgnorePublicAcls": True,
    "BlockPublicPolicy": True,
    "RestrictPublicBuckets": True,
}
ADMIN_DOCUMENT = json.dumps(
    {
        "Version": "2012-10-17",
        "Statement": [{"Effect": "Allow", "Action": "*", "Resource": "*"}],
    }
)


def session() -> boto3.Session:
    """Regional session for the moto simulator.

    The process is pointed at moto's dummy credentials so the default
    credential chain cannot pick up a real access key, session token, or
    profile. No long-term key is passed into the client constructor.
    """
    os.environ["AWS_ACCESS_KEY_ID"] = "testing"
    os.environ["AWS_SECRET_ACCESS_KEY"] = "testing"
    os.environ["AWS_DEFAULT_REGION"] = REGION
    os.environ.pop("AWS_SESSION_TOKEN", None)
    os.environ.pop("AWS_SECURITY_TOKEN", None)
    os.environ.pop("AWS_PROFILE", None)
    return boto3.Session(region_name=REGION)


def _password_policy(iam, *, length: int, age: int, reuse: int, symbols: bool) -> None:
    iam.update_account_password_policy(
        MinimumPasswordLength=length,
        RequireSymbols=symbols,
        RequireNumbers=True,
        RequireUppercaseCharacters=True,
        RequireLowercaseCharacters=True,
        AllowUsersToChangePassword=True,
        MaxPasswordAge=age,
        PasswordReusePrevention=reuse,
    )


def _user_with_mfa(iam, user_name: str) -> None:
    iam.create_user(UserName=user_name)
    iam.create_login_profile(UserName=user_name, Password="a-long-password-1!")
    device = iam.create_virtual_mfa_device(VirtualMFADeviceName=f"{user_name}-device")
    iam.enable_mfa_device(
        UserName=user_name,
        SerialNumber=device["VirtualMFADevice"]["SerialNumber"],
        AuthenticationCode1="123456",
        AuthenticationCode2="654321",
    )


def _backdate_key(user_name: str, access_key_id: str, days: int) -> None:
    """Set a synthetic key's create date. Used only inside the moto fixture."""
    from moto.iam.models import iam_backends

    backend = iam_backends[ACCOUNT_ID]["aws"]
    for key in backend.users[user_name].access_keys:
        if key.access_key_id == access_key_id:
            key.create_date = datetime.now(timezone.utc) - timedelta(days=days)
            return
    raise RuntimeError(f"access key {access_key_id} was not stored for {user_name}")


def _complete_public_access_block(s3, bucket: str) -> None:
    s3.put_public_access_block(
        Bucket=bucket,
        ExpectedBucketOwner=ACCOUNT_ID,
        PublicAccessBlockConfiguration=dict(_PUBLIC_ACCESS_BLOCK),
    )


def _encrypt_bucket(s3, bucket: str) -> None:
    s3.put_bucket_encryption(
        Bucket=bucket,
        ExpectedBucketOwner=ACCOUNT_ID,
        ServerSideEncryptionConfiguration={
            "Rules": [{"ApplyServerSideEncryptionByDefault": {"SSEAlgorithm": "AES256"}}]
        },
    )


def _account_public_access_block(s3control) -> None:
    """Turn on account-level Block Public Access.

    PutPublicAccessBlock on s3control takes an account id. It has no bucket
    and no ExpectedBucketOwner parameter.
    """
    payload = {
        "AccountId": ACCOUNT_ID,
        "PublicAccessBlockConfiguration": dict(_PUBLIC_ACCESS_BLOCK),
    }
    s3control.put_public_access_block(**payload)


def build_illustration_account() -> boto3.Session:
    """A synthetic account arranged so the technical checks can pass.

    Root MFA cannot be turned on inside moto. The runner overlays that one
    account-summary field and records the overlay in the evidence scope.
    """
    current = session()
    iam = current.client("iam")
    s3 = current.client("s3")
    cloudtrail = current.client("cloudtrail")
    ec2 = current.client("ec2")
    s3control = current.client("s3control")
    _password_policy(iam, length=14, age=90, reuse=24, symbols=True)
    _user_with_mfa(iam, "reader")
    iam.create_user(UserName="deploy")
    iam.create_access_key(UserName="deploy")
    s3.create_bucket(Bucket="illustration-records")
    _complete_public_access_block(s3, "illustration-records")
    _encrypt_bucket(s3, "illustration-records")
    _account_public_access_block(s3control)
    s3.create_bucket(Bucket="illustration-trail")
    _complete_public_access_block(s3, "illustration-trail")
    _encrypt_bucket(s3, "illustration-trail")
    cloudtrail.create_trail(
        Name="illustration",
        S3BucketName="illustration-trail",
        IsMultiRegionTrail=True,
        IncludeGlobalServiceEvents=True,
        EnableLogFileValidation=True,
    )
    cloudtrail.start_logging(Name="illustration")
    ec2.enable_ebs_encryption_by_default()
    return current


def build_gap_account() -> boto3.Session:
    """Synthetic misconfigurations used by the SikaStack training scenario.

    The shape matches the assumptions in the audit-readiness pack: no
    password policy, a console user without MFA, an old access key, full
    administrator on a user, a bucket with no public-access block and no
    default encryption, no CloudTrail, SSH open to the internet, and EBS
    encryption by default left off.
    """
    current = session()
    iam = current.client("iam")
    s3 = current.client("s3")
    ec2 = current.client("ec2")
    iam.create_user(UserName="finance-admin")
    iam.create_login_profile(UserName="finance-admin", Password="a-long-password-1!")
    policy = iam.create_policy(PolicyName="AdministratorAccess", PolicyDocument=ADMIN_DOCUMENT)
    iam.attach_user_policy(UserName="finance-admin", PolicyArn=policy["Policy"]["Arn"])
    iam.create_user(UserName="deploy")
    key_id = iam.create_access_key(UserName="deploy")["AccessKey"]["AccessKeyId"]
    _backdate_key("deploy", key_id, 120)
    s3.create_bucket(Bucket="sikastack-invoices")
    group_id = ec2.describe_security_groups()["SecurityGroups"][0]["GroupId"]
    ec2.authorize_security_group_ingress(
        GroupId=group_id,
        IpProtocol="tcp",
        FromPort=22,
        ToPort=22,
        CidrIp="0.0.0.0/0",
    )
    return current


class SummaryOverlay:
    """Return GetAccountSummary with selected fields replaced.

    The replacement is recorded by the caller in the evidence scope. This
    object does not hide that the underlying simulator value was different.
    """

    def __init__(self, client, overlay: dict):
        self._client = client
        self._overlay = dict(overlay)

    def get_account_summary(self):
        summary = dict(self._client.get_account_summary()["SummaryMap"])
        summary.update(self._overlay)
        return {"SummaryMap": summary}

    def __getattr__(self, name):
        return getattr(self._client, name)


ILLUSTRATION_OVERLAY = {"AccountMFAEnabled": 1, "AccountAccessKeysPresent": 0}
ILLUSTRATION_GITHUB = PROTECTED_BRANCH
GAP_GITHUB = None
