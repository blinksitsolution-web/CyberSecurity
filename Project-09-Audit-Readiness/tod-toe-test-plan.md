# Test of design and test of operating effectiveness

Two uses of the same template. Neither has been executed against a live system.

Part A is the Project 6 training audit. The procedures follow the brief. The conclusion cells are empty because no population was obtained and the policies are still draft.

Part B is the SikaStack exercise. The procedure is the automated check. The "result of the rehearsal" is the synthetic JSON. That is a walkthrough of the procedure, not a test of a customer.

A control passes design when the stated design, if it operates, meets the criterion. It passes operating effectiveness only when evidence shows it operated across the period, for a complete population or a stated sample. A single screenshot can support design. It does not, by itself, support operating effectiveness. The practical IT audit states that limit, and YYC-ACP-001 section 10 repeats it.

## Part A — YesYouCan Project 6 controls (not executed)

Training systems: Microsoft 365 and the YESYOUCAN Adverse Platform. Criteria: the draft policies, which are not effective. See the [policy gap assessment](../Project-07-Practical-IT-Audit/policy-gap-assessment.md). Until approval, a design test can only say whether the draft would address the risk. It cannot say the organisation complied with its policy.

| Control | Objective | Type and frequency | Test of design | Test of operating effectiveness | Population and exception | Conclusion |
| --- | --- | --- | --- | --- | --- | --- |
| M365-ITGC-01 | Accounts are approved before they are created or changed, and removed when no longer needed. | Manual, each joiner, mover, and leaver. Review quarterly for privileged access. | Read sections 4 and 5 of YYC-ACP-001. Walk through one request with the administrator. Confirm the approver is not the requester for privileged access. | For a sample of joiners in the period, compare the ticket with the account. For leavers, compare the separation date with the sign-in block. If no leaver occurred, write that down. Do not treat silence as a pass. | Population: accounts created, changed, or disabled in the period. Exception: access without prior approval, or sign-in still open after the approved window. | Not executed. |
| M365-ITGC-02 | MFA is enforced for the accounts the policy names. | Automated configuration, continuous. Review of exclusions at least quarterly. | Read section 6. Inspect the Conditional Access or security-defaults configuration and the exclusion list. | Attempt or inspect an authorized sign-in record for an in-scope user and for an excluded break-glass account. One screen of the policy is not the whole period. | Population: in-scope users. Exception: an in-scope user can sign in without MFA, or an exclusion has no owner. | Not executed. |
| M365-ITGC-03 | Privileged roles are limited, approved, and reviewed. | Manual review, at least quarterly. | Read section 7. Obtain the Global Administrator and other privileged-role list and the approval for each standing assignment. | Compare the quarterly review record with the role export. Look for access removed late, or a privileged account used as a daily mailbox. | Population: privileged role holders. Exception: a role with no approval or no review in the quarter. | Not executed. |
| ADV-ITGC-01 | Passwords, lockout, and session timeout match the approved baseline. | Automated configuration. | Read section 8 and Annex 2. Record the configured values. If Annex 2 is still "Approve / revise", the criterion is not set, and the design is not yet testable against a number. | Use an authorized test account to observe lockout and timeout, or obtain logs for the period. Do not use a student account. | Population: the production configuration over the period, plus test or log evidence. Exception: a value weaker than the approved baseline, with no exception record. | Not executed. Criterion not approved. |
| ADV-ITGC-02 | Users can do only what their role allows. | Automated enforcement of a manual matrix. | Read section 9. Obtain the role-permission matrix. | For one account in each role, attempt one permitted action and one forbidden action, in a test that does not expose student data. | Population: roles in the matrix. Exception: a permission the matrix does not allow, or an unlogged override. | Not executed. Matrix not attached. |
| ADV-ITAC-01 | Commission type, value, and calculation match the approved schedule. | Automated calculation. Change control each time the schedule changes. Reconciliation at least monthly. | Read YYC-FIN-002 sections 5 to 10. Obtain the fee schedule. If Annex 3 is blank, there is no approved rate to test. | Recalculate a sample of transactions from the rule version in force on that date. Trace one change from request to approval to the live value. Inspect one monthly reconciliation. | Population: transactions in the period, and configuration changes. Exception: a difference from the independent calculation, or a change with no separate approver. | Not executed. No approved schedule. |

Sampling is not specified here because no population was produced. A later working paper should state the population source, how completeness was checked, the sample size, and the reason. An exception is investigated before it is called a failure. Missing evidence is a scope limitation, not a silent pass.

## Part B — SikaStack automated checks (rehearsed on synthetic data)

Fictional company. The procedure is the same shape: design is the pass rule in [automated-checks.csv](../Project-08-Control-Crosswalk/automated-checks.csv); operating effectiveness would be the check result across the period. The rehearsal ran once, on a simulator, on 9 December 2026. One run is not a period. The JSON file is not stored in this repository.

| Check | Design (the pass rule) | Rehearsal result | What an operating-effectiveness test would still need | Conclusion on SikaStack |
| --- | --- | --- | --- | --- |
| aws.iam.root_mfa | `AccountMFAEnabled` is 1 | Fail | Account summaries or equivalent exports through the period, not one day | Not tested. No customer account. |
| aws.iam.root_access_keys | `AccountAccessKeysPresent` is 0 | Pass in the simulator only | The same export from the real account | Not tested. |
| aws.iam.password_policy | Length 14, complexity, age ≤ 90, reuse ≥ 24 | Fail | The policy as set, and evidence it was not weakened during the period | Not tested. |
| aws.iam.console_user_mfa | Every console user has an MFA device | Fail (`finance-admin`) | Credential report for the period | Not tested. |
| aws.iam.access_key_age | No active key older than 90 days | Fail | Key inventory with create dates | Not tested. |
| aws.iam.no_direct_administrator_access | No user has `AdministratorAccess` directly or via a group | Fail | Policy attachment list. Other full-admin policies are a residual risk the check does not see. | Not tested. |
| aws.s3.account_public_access_block | Four block-public-access flags true | Fail | Account-level configuration | Not tested. |
| aws.s3.bucket_public_access_block | Same four flags on every bucket | Fail (`sikastack-invoices`) | Every bucket, including ones created mid-period | Not tested. |
| aws.s3.default_encryption | AES256 or aws:kms on every bucket | Fail | Bucket encryption configuration | Not tested. |
| aws.cloudtrail.multi_region_logging | A multi-region trail is logging and includes global events | Fail | Trail status through the period | Not tested. |
| aws.cloudtrail.log_file_validation | Every logging trail validates log files | Fail | Trail configuration | Not tested. |
| aws.ec2.no_unrestricted_ssh | No rule opens port 22 to the internet | Fail | Security-group history, not only the current rule | Not tested. |
| aws.ec2.ebs_encryption_by_default | Enabled in the region | Fail | Each region the company uses | Not tested. |
| github.branch.protection | Protection present; force-push and deletion blocked | Fail | Protection settings, and a sample of merges | Not tested. |
| github.branch.required_reviews | At least one approving review | Fail | Pull requests in the period | Not tested. |

The rehearsal result recorded in this pack is 14 failures and 1 pass. The evidence file and the checker are not in this repository. The pass rules are in [automated-checks.csv](../Project-08-Control-Crosswalk/automated-checks.csv).
