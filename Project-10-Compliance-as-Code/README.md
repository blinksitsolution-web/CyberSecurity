# Compliance checks

Portfolio project 10. Original course label: none. This is individual portfolio code I prepared after the coursework, not a numbered Maxim Nyansa or YesYouCan assignment.

## Overview

I wrote a small Python package that runs fifteen control checks and stores the result as hashed JSON. Thirteen checks call AWS APIs through a boto3 session the caller supplies. Two read a GitHub branch-protection document. The command-line entry point builds a synthetic account with moto. It does not read ambient cloud credentials and it does not call GitHub.

The AWS checks in this repository were tested against mocked AWS resources; a live sandbox run is planned. A pass here is not a production assessment and it is not a customer result.

The pass rules and the framework labels come from [crosswalk.yaml](../Project-09-Control-Crosswalk/crosswalk.yaml). Each check is mapped there to Act 843 section 28, an ISO/IEC 27001:2022 Annex A control, and a 2017 Trust Services Criterion.

## Objective

Show the shape of a scheduled control check: a stated pass rule, a recorded observation, a UTC timestamp, and a SHA-256 hash, with tests that do not need a cloud account.

## Approach

`run_aws_checks(session, parameters)` is the function a later connector would call with a real session. This portfolio does not ship a command that does that.

From the repository root, with the requirements installed:

```bash
mkdir -p out
PYTHONPATH=Project-10-Compliance-as-Code python3 -m compliance_checks --profile illustration --output out/illustration.json
PYTHONPATH=Project-10-Compliance-as-Code python3 -m compliance_checks --profile gaps --output out/gaps.json
pytest
```

The output path has to resolve to a file inside the current directory. A path that leaves that directory, including through `..` or a symlink, is refused.

`--profile illustration` builds a synthetic account arranged so the checks pass. Moto cannot turn on root MFA, so I overlay that field. The overlay is in `scope.account_summary_overlay` and on the two root observations, and I say so in the evidence.

`--profile gaps` builds the misconfigurations assumed for [SikaStack Ltd](../Project-11-Audit-Readiness/). The committed rehearsal is [examples/sikastack-scenario-evidence.json](examples/sikastack-scenario-evidence.json). Fourteen checks fail. The root-access-key check passes only because the simulator reports no root keys.

`bundle_sha256` is the SHA-256 of the canonical JSON of the bundle with that field removed. Each check has `observation_sha256` over its observation only. Canonical JSON sorts keys and uses compact separators. `compliance_checks.evidence.verify_bundle` recomputes both.

An API error such as access denied is recorded as `error`, not as a control failure.

## Key Findings

The pass rules in the package:

| Check | Pass rule |
| --- | --- |
| `aws.iam.root_mfa` | Root MFA is enabled. |
| `aws.iam.root_access_keys` | No root access keys. |
| `aws.iam.password_policy` | Length at least 14, complexity, maximum age 90 days, reuse prevention 24. |
| `aws.iam.console_user_mfa` | Every user with a console password has an MFA device. |
| `aws.iam.access_key_age` | No active key older than 90 days. Inactive keys are reported and do not fail the check. |
| `aws.iam.no_direct_administrator_access` | No user has `AdministratorAccess` directly or through a group. Other policies that also grant full admin are not evaluated. |
| `aws.s3.account_public_access_block` | All four account-level Block Public Access settings are on. |
| `aws.s3.bucket_public_access_block` | The same four settings are on for every bucket. |
| `aws.s3.default_encryption` | Every bucket defaults to AES256 or `aws:kms`. |
| `aws.ec2.ebs_encryption_by_default` | EBS encryption by default is on in the client region. |
| `aws.cloudtrail.multi_region_logging` | A multi-region trail that includes global events is logging. |
| `aws.cloudtrail.log_file_validation` | Every logging trail validates log files. |
| `aws.ec2.no_unrestricted_ssh` | No security group allows port 22 from the whole internet. |
| `github.branch.protection` | The branch is protected, and force-push and deletion are blocked. |
| `github.branch.required_reviews` | At least one approving review is required. |

The password-policy numbers are this module’s baseline. Draft policy YYC-ACP-001 proposes 12 characters for a different system, and that proposal is not approved. The two numbers are not the same control.

The SikaStack rehearsal records 14 failures and 1 pass. That count belongs to the simulator. It is not a measure of a customer.

## Challenges and Limitations

Moto cannot set root MFA, so a passing illustration is not a clean API result for that one field. I overlay it and I label the overlay. The command also refuses to read ambient AWS credentials, which means I cannot accidentally point this portfolio at a real account. A pass here is still not a customer result.

## Lessons Learned

Fourteen failures in the gap profile are useful only because they point at the mocked account and the hash. They are not a finding about SikaStack Ltd.

## Recommendations

The package does not recommend changes to a real account. The gap profile is the input to the [SikaStack memo](../Project-11-Audit-Readiness/advisory-memo.md), which lists what would be closed in a real account if that scenario were the true position. A pass on the illustration profile, including the overlaid root-MFA field, is not evidence from an AWS account.

## Files

- [compliance_checks/](compliance_checks/) — the fifteen checks, the synthetic profiles, the evidence hashing, and the command-line entry point.
- [examples/sikastack-scenario-evidence.json](examples/sikastack-scenario-evidence.json) — the committed rehearsal of the gap profile. The account number in the file is the simulator’s account.
- [tests/](tests/) — moto tests for the pass and fail paths, the path confinement of `--output`, and a fake HTTP handler for the GitHub checks, including a 404 for “no branch protection”.
- [../.github/workflows/lint-and-test.yml](../.github/workflows/lint-and-test.yml) — installs the hashed pins and runs Ruff and pytest. No secret is required.

## Skills Demonstrated

Stating a pass rule before looking at a result, separating a simulator pass from a customer result, hashing the evidence, and refusing an output path that leaves the working directory.
