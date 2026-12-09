"""AWS checks. Each one reads a boto3 client and returns a pass, fail, or error."""

from datetime import datetime, timezone

from botocore.exceptions import ClientError

from compliance_checks.models import CheckResult

PUBLIC_ACCESS_FLAGS = (
    "BlockPublicAcls",
    "IgnorePublicAcls",
    "BlockPublicPolicy",
    "RestrictPublicBuckets",
)


def _code(exc: ClientError) -> str:
    return exc.response.get("Error", {}).get("Code", "ClientError")


def _as_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value.astimezone(timezone.utc)


def _error(check_id: str, title: str, code: str, statement: str) -> CheckResult:
    return CheckResult(
        check_id=check_id,
        title=title,
        result="error",
        statement=statement,
        observation={"error_code": code},
    )


def check_root_mfa(iam) -> CheckResult:
    check_id = "aws.iam.root_mfa"
    title = "Root account MFA is enabled"
    try:
        summary = iam.get_account_summary()["SummaryMap"]
    except ClientError as exc:
        return _error(check_id, title, _code(exc), "GetAccountSummary failed.")
    enabled = summary.get("AccountMFAEnabled")
    if enabled == 1:
        result, statement = "pass", "Account summary reports root MFA as enabled."
    elif enabled == 0:
        result, statement = "fail", "Account summary reports root MFA as not enabled."
    else:
        result, statement = "error", "Account summary did not include AccountMFAEnabled."
    return CheckResult(
        check_id=check_id,
        title=title,
        result=result,
        statement=statement,
        observation={"AccountMFAEnabled": enabled},
    )


def check_root_access_keys(iam) -> CheckResult:
    check_id = "aws.iam.root_access_keys"
    title = "Root account has no access keys"
    try:
        summary = iam.get_account_summary()["SummaryMap"]
    except ClientError as exc:
        return _error(check_id, title, _code(exc), "GetAccountSummary failed.")
    present = summary.get("AccountAccessKeysPresent")
    if present == 0:
        result, statement = "pass", "Account summary reports no root access keys."
    elif present == 1:
        result, statement = "fail", "Account summary reports root access keys are present."
    else:
        result, statement = "error", "Account summary did not include AccountAccessKeysPresent."
    return CheckResult(
        check_id=check_id,
        title=title,
        result=result,
        statement=statement,
        observation={"AccountAccessKeysPresent": present},
    )


def check_password_policy(iam, parameters: dict) -> CheckResult:
    check_id = "aws.iam.password_policy"
    title = "IAM account password policy meets the stated baseline"
    minimum = int(parameters["minimum_password_length"])
    max_age = int(parameters["max_password_age_days"])
    reuse = int(parameters["password_reuse_prevention"])
    try:
        policy = iam.get_account_password_policy()["PasswordPolicy"]
    except ClientError as exc:
        code = _code(exc)
        if code == "NoSuchEntity":
            return CheckResult(
                check_id=check_id,
                title=title,
                result="fail",
                statement="No IAM account password policy is set.",
                observation={"password_policy": None},
            )
        return _error(check_id, title, code, "GetAccountPasswordPolicy failed.")
    problems = []
    if int(policy.get("MinimumPasswordLength", 0)) < minimum:
        problems.append(f"minimum length is below {minimum}")
    for flag in (
        "RequireSymbols",
        "RequireNumbers",
        "RequireUppercaseCharacters",
        "RequireLowercaseCharacters",
    ):
        if not policy.get(flag):
            problems.append(f"{flag} is not required")
    age = policy.get("MaxPasswordAge")
    if age is None or not (1 <= int(age) <= max_age):
        problems.append(f"MaxPasswordAge is not between 1 and {max_age}")
    remembered = int(policy.get("PasswordReusePrevention") or 0)
    if remembered < reuse:
        problems.append(f"password reuse prevention is below {reuse}")
    observed = {
        "MinimumPasswordLength": policy.get("MinimumPasswordLength"),
        "RequireSymbols": policy.get("RequireSymbols"),
        "RequireNumbers": policy.get("RequireNumbers"),
        "RequireUppercaseCharacters": policy.get("RequireUppercaseCharacters"),
        "RequireLowercaseCharacters": policy.get("RequireLowercaseCharacters"),
        "MaxPasswordAge": policy.get("MaxPasswordAge"),
        "PasswordReusePrevention": policy.get("PasswordReusePrevention"),
        "baseline": {
            "minimum_password_length": minimum,
            "max_password_age_days": max_age,
            "password_reuse_prevention": reuse,
        },
    }
    if problems:
        return CheckResult(
            check_id=check_id,
            title=title,
            result="fail",
            statement="Password policy does not meet the baseline: " + "; ".join(problems) + ".",
            observation=observed,
        )
    return CheckResult(
        check_id=check_id,
        title=title,
        result="pass",
        statement="Password policy meets the length, complexity, age, and reuse baseline.",
        observation=observed,
    )


def _console_users(iam) -> tuple[list[dict], str | None]:
    users = []
    paginator = iam.get_paginator("list_users")
    for page in paginator.paginate():
        for user in page.get("Users", []):
            name = user["UserName"]
            try:
                iam.get_login_profile(UserName=name)
                has_console = True
            except ClientError as exc:
                if _code(exc) == "NoSuchEntity":
                    has_console = False
                else:
                    return [], _code(exc)
            mfa = iam.list_mfa_devices(UserName=name)["MFADevices"]
            users.append(
                {"user_name": name, "console_password": has_console, "mfa_devices": len(mfa)}
            )
    return users, None


def check_console_mfa(iam) -> CheckResult:
    check_id = "aws.iam.console_user_mfa"
    title = "IAM users with a console password have MFA"
    users, error = _console_users(iam)
    if error:
        return _error(check_id, title, error, "Listing console users or MFA devices failed.")
    missing = [user["user_name"] for user in users if user["console_password"] and user["mfa_devices"] < 1]
    if missing:
        statement = "Console users without MFA: " + ", ".join(missing) + "."
        result = "fail"
    else:
        statement = "Every IAM user with a console password has at least one MFA device."
        result = "pass"
    return CheckResult(
        check_id=check_id,
        title=title,
        result=result,
        statement=statement,
        observation={"users": users, "console_users_without_mfa": missing},
    )


def check_access_key_age(iam, parameters: dict, *, now: datetime | None = None) -> CheckResult:
    check_id = "aws.iam.access_key_age"
    title = "Active IAM access keys are within the maximum age"
    max_days = int(parameters["access_key_max_age_days"])
    clock = _as_utc(now or datetime.now(timezone.utc))
    stale = []
    keys = []
    try:
        paginator = iam.get_paginator("list_users")
        for page in paginator.paginate():
            for user in page.get("Users", []):
                name = user["UserName"]
                metadata = iam.list_access_keys(UserName=name)["AccessKeyMetadata"]
                for key in metadata:
                    created = _as_utc(key["CreateDate"])
                    age_days = (clock - created).days
                    record = {
                        "user_name": name,
                        "access_key_id_last4": key["AccessKeyId"][-4:],
                        "status": key["Status"],
                        "create_date": created.strftime("%Y-%m-%dT%H:%M:%SZ"),
                        "age_days": age_days,
                    }
                    keys.append(record)
                    if key["Status"] == "Active" and age_days > max_days:
                        stale.append(record)
    except ClientError as exc:
        return _error(check_id, title, _code(exc), "Listing access keys failed.")
    if stale:
        result = "fail"
        statement = f"{len(stale)} active access key(s) are older than {max_days} days."
    else:
        result = "pass"
        statement = f"No active access key is older than {max_days} days."
    return CheckResult(
        check_id=check_id,
        title=title,
        result=result,
        statement=statement,
        observation={
            "as_of": clock.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "max_age_days": max_days,
            "keys": keys,
            "stale_active_keys": stale,
        },
    )


def _administrator_paths(iam, user_name: str) -> list[dict]:
    paths = []
    attached = iam.list_attached_user_policies(UserName=user_name)["AttachedPolicies"]
    for policy in attached:
        if _is_administrator(policy["PolicyName"], policy["PolicyArn"]):
            paths.append({"user_name": user_name, "via": "user", "policy_arn": policy["PolicyArn"]})
    groups = iam.list_groups_for_user(UserName=user_name)["Groups"]
    for group in groups:
        group_name = group["GroupName"]
        group_policies = iam.list_attached_group_policies(GroupName=group_name)["AttachedPolicies"]
        for policy in group_policies:
            if _is_administrator(policy["PolicyName"], policy["PolicyArn"]):
                paths.append(
                    {
                        "user_name": user_name,
                        "via": "group",
                        "group_name": group_name,
                        "policy_arn": policy["PolicyArn"],
                    }
                )
    return paths


def _is_administrator(name: str, arn: str) -> bool:
    return name == "AdministratorAccess" or arn.endswith(":policy/AdministratorAccess")


def check_no_administrator_access(iam) -> CheckResult:
    check_id = "aws.iam.no_direct_administrator_access"
    title = "IAM users are not granted AdministratorAccess directly or through a group"
    try:
        found = []
        paginator = iam.get_paginator("list_users")
        for page in paginator.paginate():
            for user in page.get("Users", []):
                found.extend(_administrator_paths(iam, user["UserName"]))
    except ClientError as exc:
        return _error(check_id, title, _code(exc), "Listing IAM users or attached policies failed.")
    if found:
        result = "fail"
        statement = "AdministratorAccess is attached to one or more IAM users."
    else:
        result = "pass"
        statement = "No IAM user has AdministratorAccess attached directly or through a group."
    return CheckResult(
        check_id=check_id,
        title=title,
        result=result,
        statement=statement,
        observation={
            "matches": found,
            "limit": (
                "Looks for the policy named AdministratorAccess. "
                "It does not read other policy documents for equivalent actions."
            ),
        },
    )


def _block_is_complete(config: dict | None) -> bool:
    if not config:
        return False
    return all(config.get(flag) is True for flag in PUBLIC_ACCESS_FLAGS)


def check_account_public_access_block(session) -> CheckResult:
    check_id = "aws.s3.account_public_access_block"
    title = "S3 account-level Block Public Access is fully enabled"
    try:
        account = session.client("sts").get_caller_identity()["Account"]
        config = session.client("s3control").get_public_access_block(AccountId=account)[
            "PublicAccessBlockConfiguration"
        ]
    except ClientError as exc:
        code = _code(exc)
        if code == "NoSuchPublicAccessBlockConfiguration":
            return CheckResult(
                check_id=check_id,
                title=title,
                result="fail",
                statement="No S3 account-level Block Public Access configuration is set.",
                observation={"configuration": None},
            )
        return _error(check_id, title, code, "Reading the account public access block failed.")
    observed = {flag: config.get(flag) for flag in PUBLIC_ACCESS_FLAGS}
    if _block_is_complete(config):
        result, statement = "pass", "All four account-level Block Public Access settings are on."
    else:
        result, statement = "fail", "One or more account-level Block Public Access settings are off."
    return CheckResult(
        check_id=check_id, title=title, result=result, statement=statement, observation=observed
    )


def check_bucket_public_access_block(s3) -> CheckResult:
    check_id = "aws.s3.bucket_public_access_block"
    title = "Every S3 bucket has Block Public Access fully enabled"
    try:
        names = [bucket["Name"] for bucket in s3.list_buckets().get("Buckets", [])]
    except ClientError as exc:
        return _error(check_id, title, _code(exc), "ListBuckets failed.")
    rows = []
    failures = []
    for name in names:
        try:
            config = s3.get_public_access_block(Bucket=name)["PublicAccessBlockConfiguration"]
            complete = _block_is_complete(config)
            rows.append({"bucket": name, "complete": complete})
            if not complete:
                failures.append(name)
        except ClientError as exc:
            code = _code(exc)
            if code == "NoSuchPublicAccessBlockConfiguration":
                rows.append({"bucket": name, "complete": False})
                failures.append(name)
            else:
                return _error(check_id, title, code, f"Reading Block Public Access for {name} failed.")
    if failures:
        result = "fail"
        statement = "Buckets without a complete Block Public Access configuration: " + ", ".join(failures) + "."
    else:
        result = "pass"
        statement = "Every bucket in the account has all four Block Public Access settings on."
        if not names:
            statement = "The account has no S3 buckets. There is no bucket-level public access block to fail."
    return CheckResult(
        check_id=check_id,
        title=title,
        result=result,
        statement=statement,
        observation={"buckets": rows, "failures": failures},
    )


def check_bucket_encryption(s3) -> CheckResult:
    check_id = "aws.s3.default_encryption"
    title = "Every S3 bucket has default encryption"
    try:
        names = [bucket["Name"] for bucket in s3.list_buckets().get("Buckets", [])]
    except ClientError as exc:
        return _error(check_id, title, _code(exc), "ListBuckets failed.")
    rows = []
    failures = []
    for name in names:
        try:
            rules = s3.get_bucket_encryption(Bucket=name)["ServerSideEncryptionConfiguration"]["Rules"]
            algorithm = rules[0]["ApplyServerSideEncryptionByDefault"]["SSEAlgorithm"]
            rows.append({"bucket": name, "algorithm": algorithm})
            if algorithm not in {"AES256", "aws:kms"}:
                failures.append(name)
        except ClientError as exc:
            code = _code(exc)
            if code == "ServerSideEncryptionConfigurationNotFoundError":
                rows.append({"bucket": name, "algorithm": None})
                failures.append(name)
            else:
                return _error(check_id, title, code, f"Reading encryption for {name} failed.")
    if failures:
        result = "fail"
        statement = "Buckets without default AES256 or aws:kms encryption: " + ", ".join(failures) + "."
    else:
        result = "pass"
        statement = "Every bucket uses AES256 or aws:kms default encryption."
        if not names:
            statement = "The account has no S3 buckets."
    return CheckResult(
        check_id=check_id,
        title=title,
        result=result,
        statement=statement,
        observation={"buckets": rows, "failures": failures},
    )


def _trails(cloudtrail) -> list[dict]:
    described = cloudtrail.describe_trails(includeShadowTrails=True).get("trailList", [])
    rows = []
    for trail in described:
        status = cloudtrail.get_trail_status(Name=trail["TrailARN"])
        rows.append(
            {
                "name": trail.get("Name"),
                "trail_arn": trail.get("TrailARN"),
                "is_multi_region": bool(trail.get("IsMultiRegionTrail")),
                "include_global_service_events": bool(trail.get("IncludeGlobalServiceEvents")),
                "log_file_validation": bool(trail.get("LogFileValidationEnabled")),
                "is_logging": bool(status.get("IsLogging")),
            }
        )
    return rows


def check_cloudtrail_logging(cloudtrail) -> CheckResult:
    check_id = "aws.cloudtrail.multi_region_logging"
    title = "A multi-region CloudTrail is logging"
    try:
        rows = _trails(cloudtrail)
    except ClientError as exc:
        return _error(check_id, title, _code(exc), "Describing CloudTrail trails failed.")
    good = [
        row
        for row in rows
        if row["is_multi_region"] and row["include_global_service_events"] and row["is_logging"]
    ]
    if good:
        result = "pass"
        statement = "At least one multi-region trail that includes global events is logging."
    else:
        result = "fail"
        statement = "No multi-region CloudTrail that includes global service events is logging."
    return CheckResult(
        check_id=check_id,
        title=title,
        result=result,
        statement=statement,
        observation={"trails": rows},
    )


def check_cloudtrail_validation(cloudtrail) -> CheckResult:
    check_id = "aws.cloudtrail.log_file_validation"
    title = "Logging CloudTrail trails validate log files"
    try:
        rows = _trails(cloudtrail)
    except ClientError as exc:
        return _error(check_id, title, _code(exc), "Describing CloudTrail trails failed.")
    logging = [row for row in rows if row["is_logging"]]
    missing = [row["name"] for row in logging if not row["log_file_validation"]]
    if logging and not missing:
        result = "pass"
        statement = "Every trail that is logging has log-file validation enabled."
    else:
        result = "fail"
        if not logging:
            statement = "No CloudTrail is logging, so log-file validation cannot be shown."
        else:
            statement = "Logging trails without log-file validation: " + ", ".join(missing) + "."
    return CheckResult(
        check_id=check_id,
        title=title,
        result=result,
        statement=statement,
        observation={"trails": rows, "logging_without_validation": missing},
    )


def _opens_ssh(permission: dict) -> bool:
    protocol = permission.get("IpProtocol")
    if protocol not in {"tcp", "-1", "6"}:
        return False
    if protocol == "-1":
        includes_ssh = True
    else:
        start = permission.get("FromPort")
        end = permission.get("ToPort")
        includes_ssh = start is not None and end is not None and start <= 22 <= end
    if not includes_ssh:
        return False
    ranges = [item.get("CidrIp") for item in permission.get("IpRanges", [])]
    ranges += [item.get("CidrIpv6") for item in permission.get("Ipv6Ranges", [])]
    return "0.0.0.0/0" in ranges or "::/0" in ranges


def check_unrestricted_ssh(ec2) -> CheckResult:
    check_id = "aws.ec2.no_unrestricted_ssh"
    title = "No security group allows SSH from the whole internet"
    try:
        groups = []
        paginator = ec2.get_paginator("describe_security_groups")
        for page in paginator.paginate():
            groups.extend(page.get("SecurityGroups", []))
    except ClientError as exc:
        return _error(check_id, title, _code(exc), "Describing security groups failed.")
    openings = []
    for group in groups:
        for permission in group.get("IpPermissions", []):
            if _opens_ssh(permission):
                openings.append(
                    {
                        "group_id": group.get("GroupId"),
                        "group_name": group.get("GroupName"),
                        "protocol": permission.get("IpProtocol"),
                        "from_port": permission.get("FromPort"),
                        "to_port": permission.get("ToPort"),
                    }
                )
    if openings:
        result = "fail"
        statement = f"{len(openings)} security-group rule(s) allow SSH from 0.0.0.0/0 or ::/0."
    else:
        result = "pass"
        statement = "No security group allows port 22 from 0.0.0.0/0 or ::/0."
    return CheckResult(
        check_id=check_id,
        title=title,
        result=result,
        statement=statement,
        observation={"openings": openings},
    )


def check_ebs_encryption(ec2) -> CheckResult:
    check_id = "aws.ec2.ebs_encryption_by_default"
    title = "EBS encryption by default is enabled"
    try:
        enabled = bool(ec2.get_ebs_encryption_by_default()["EbsEncryptionByDefault"])
    except ClientError as exc:
        return _error(check_id, title, _code(exc), "Reading EBS encryption by default failed.")
    if enabled:
        result, statement = "pass", "EBS encryption by default is enabled in this region."
    else:
        result, statement = "fail", "EBS encryption by default is not enabled in this region."
    return CheckResult(
        check_id=check_id,
        title=title,
        result=result,
        statement=statement,
        observation={"EbsEncryptionByDefault": enabled, "region_scope": "client region only"},
    )


def run_aws_checks(session, parameters: dict, *, now: datetime | None = None) -> list[CheckResult]:
    """Run the AWS checks with the caller's session.

    Region is the session's region. Tests use ``us-east-1``.
    """
    iam = session.client("iam")
    s3 = session.client("s3")
    cloudtrail = session.client("cloudtrail")
    ec2 = session.client("ec2")
    return [
        check_root_mfa(iam),
        check_root_access_keys(iam),
        check_password_policy(iam, parameters),
        check_console_mfa(iam),
        check_access_key_age(iam, parameters, now=now),
        check_no_administrator_access(iam),
        check_account_public_access_block(session),
        check_bucket_public_access_block(s3),
        check_bucket_encryption(s3),
        check_cloudtrail_logging(cloudtrail),
        check_cloudtrail_validation(cloudtrail),
        check_unrestricted_ssh(ec2),
        check_ebs_encryption(ec2),
    ]
