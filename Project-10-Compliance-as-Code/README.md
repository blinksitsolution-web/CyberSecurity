# Compliance checks

Portfolio project 10. Original course label: none. This is individual portfolio code prepared after the coursework, not a numbered Maxim Nyansa or YesYouCan assignment.

| | |
| --- | --- |
| Context | A small compliance-as-code module for the portfolio. It shows the shape of a scheduled control check that stores hashed evidence. |
| Scope | Thirteen AWS checks and two GitHub branch-protection checks. No Microsoft 365, Entra ID, or customer account is connected. |
| Method | Each check calls a boto3 client or reads a GitHub protection document, compares the result with the pass rule in [crosswalk.yaml](../Project-09-Control-Crosswalk/crosswalk.yaml), and writes JSON with a UTC timestamp and SHA-256 hashes. |
| Frameworks | The YAML maps every check to Act 843 section 28, an ISO/IEC 27001:2022 Annex A control, and a 2017 Trust Services Criterion. |
| Deliverables | The `compliance_checks` package, unit tests, two sample evidence files, and a GitHub Actions workflow that runs lint and tests without secrets. |
| Role | James Ackah-Blay. Individual portfolio code. The samples are synthetic. |
| Outcome | `pytest` covers the pass and fail paths without credentials. A passing illustration overlays the two root account-summary fields the simulator cannot change, and the evidence says so. |

## Checks

| Check | Pass rule, in short |
| --- | --- |
| `aws.iam.root_mfa` | Root MFA is enabled. |
| `aws.iam.root_access_keys` | No root access keys. |
| `aws.iam.password_policy` | Length at least 14, complexity, maximum age 90 days, reuse prevention 24. |
| `aws.iam.console_user_mfa` | Every user with a console password has an MFA device. |
| `aws.iam.access_key_age` | No active key older than 90 days. Inactive keys are reported and do not fail. |
| `aws.iam.no_direct_administrator_access` | No user has `AdministratorAccess` directly or through a group. Other policies that also grant full admin are not evaluated. |
| `aws.s3.account_public_access_block` | All four account-level Block Public Access settings are on. |
| `aws.s3.bucket_public_access_block` | The same four settings are on for every bucket. |
| `aws.s3.default_encryption` | Every bucket defaults to AES256 or `aws:kms`. |
| `aws.cloudtrail.multi_region_logging` | A multi-region trail that includes global events is logging. |
| `aws.cloudtrail.log_file_validation` | Every logging trail validates log files. |
| `aws.ec2.no_unrestricted_ssh` | No security group allows port 22 from the whole internet. |
| `aws.ec2.ebs_encryption_by_default` | EBS encryption by default is on in the client region. |
| `github.branch.protection` | The branch is protected, and force-push and deletion are blocked. |
| `github.branch.required_reviews` | At least one approving review is required. |

The password-policy numbers are this module's baseline. Draft policy YYC-ACP-001 proposes 12 characters for a different system, and that proposal is not approved. Do not mix the two numbers.

An API error such as access denied is recorded as `error`, not as a control failure.

## Run the synthetic profiles

From the repository root, with the requirements installed:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdir -p out
PYTHONPATH=Project-10-Compliance-as-Code python3 -m compliance_checks --profile illustration --output out/illustration.json
PYTHONPATH=Project-10-Compliance-as-Code python3 -m compliance_checks --profile gaps --output out/gaps.json
pytest
```

The output path has to resolve to a file inside the current directory. A path that leaves that directory, including through `..` or a symlink, is refused.

`--profile illustration` builds a synthetic account arranged so the checks pass. Root MFA is overlaid because the simulator cannot turn that field on. The overlay is in `scope.account_summary_overlay` and on the two root observations.

`--profile gaps` builds the misconfigurations assumed for [SikaStack Ltd](../Project-11-Audit-Readiness/). The committed rehearsal is [examples/sikastack-scenario-evidence.json](examples/sikastack-scenario-evidence.json). Fourteen checks fail. The root-access-key check passes only because the simulator reports no root keys.

The command does not read ambient AWS credentials and does not call GitHub. `run_aws_checks(session, parameters)` is the function a later connector would call with a real session. This portfolio does not ship a command that does that, so the workflow cannot pick up a credential by accident.

## Evidence

`bundle_sha256` is the SHA-256 of the canonical JSON of the document with that field removed. Each check has `observation_sha256` over its observation only. Canonical JSON sorts keys and uses compact separators. `compliance_checks.evidence.verify_bundle` recomputes both.

## Tests and workflow

[`.github/workflows/lint-and-test.yml`](../.github/workflows/lint-and-test.yml) installs [`requirements.lock`](../requirements.lock) with hash checking and binary wheels only, runs Ruff on this package, the crosswalk, and `tests/`, then runs pytest. No secret is required. AWS tests use moto. The GitHub client is tested with a fake HTTP handler, including a 404, which means "no branch protection".
