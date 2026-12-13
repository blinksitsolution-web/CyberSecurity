# Gap assessment — SikaStack Ltd (fictional)

Training scenario. Every "current state" cell is an assumption or a result from the synthetic rehearsal. The AWS checks were tested against mocked AWS resources; a live sandbox run is planned. It is not an observation of a customer.

The buyer conversation assumed here is a first security review, not a SOC 2 examination and not an ISO certification audit.

| # | Topic | Criterion | Assumed current state | Gap | What would close it |
| --- | --- | --- | --- | --- | --- |
| 1 | Registration | Act 843 s.27(1), s.46(3), s.53 | Not registered. Assumption. | Open | Certificate of registration, purpose entries, and the renewal date. Section 50, as read, requires renewal every two years. |
| 2 | Notice and purpose | Act 843 s.22, s.23, s.27(2); SOC 2 P1.1 | No privacy notice was provided in the scenario. | Open | A notice that names the controller, the purpose, whether the data is mandatory, the recipients, and the right of access. |
| 3 | Lawful basis | Act 843 s.18, s.20; SOC 2 P2.1 | Not documented. Assumption. | Open | A record of the ground relied on for customer and invoice data. Consent is not the only ground in section 20. |
| 4 | Special and marketing data | Act 843 s.37, s.40 | The product is invoicing. The scenario does not say special-category data or direct marketing is processed. | Not indicated | Confirm in writing. If marketing mail is sent, section 40 requires prior written consent. |
| 5 | Retention | Act 843 s.24; SOC 2 P4.2, P4.3 | No retention schedule. Assumption. | Open | A schedule, and a destruction method that prevents reconstruction. |
| 6 | Security programme | Act 843 s.28; ISO A.5.1; SOC 2 CC5.3 | No approved information-security policy in the scenario. | Open | A short policy the 18-person company will actually operate, mapped to the checks below. |
| 7 | Root MFA | s.28; ISO A.8.5; CC6.1 | Synthetic check `aws.iam.root_mfa` failed. | Open | Account summary showing `AccountMFAEnabled` = 1, from the real account. |
| 8 | Root access keys | s.28; ISO A.8.2; CC6.1 | Synthetic check passed because the simulator reports no root keys. | Not demonstrated | Do not treat the pass as a customer result. Ask for the real account summary. |
| 9 | Password policy | s.28; ISO A.5.17; CC6.1 | Synthetic check failed. No policy was set. | Open | A policy meeting the check baseline, or a documented different baseline. |
| 10 | Console MFA | s.28; ISO A.8.5; CC6.1 | Synthetic user `finance-admin` has a console password and no MFA. | Open | Login profile and MFA device list. |
| 11 | Access-key age | s.28; ISO A.5.17; CC6.1 | Synthetic key for `deploy` is older than 90 days. | Open | Active keys within the limit, or a recorded exception. |
| 12 | Administrator access | s.28; ISO A.8.2; CC6.3 | Synthetic user has `AdministratorAccess`. | Open | Removal, or a time-bound role with a named owner. The check does not read other policies that also grant full admin. |
| 13 | S3 public access | s.28; ISO A.8.3; CC6.6 | Account and bucket `sikastack-invoices` have no Block Public Access configuration in the synthetic account. | Open | All four settings true at account and bucket level. |
| 14 | S3 and EBS encryption | s.28; ISO A.8.24; CC6.1 | Default encryption and EBS encryption by default failed in the synthetic account. | Open | AES256 or `aws:kms` on buckets, and EBS encryption by default in every region in use. The check sees one region. |
| 15 | Logging | s.28(2)(c); ISO A.8.15; CC7.2 | No CloudTrail in the synthetic account, so log-file validation also fails. | Open | A multi-region trail that is logging, includes global events, and validates log files. |
| 16 | Network exposure | s.28; ISO A.8.20; CC6.6 | A security group allows SSH from `0.0.0.0/0` in the synthetic account. | Open | Remove the rule or replace it with a restricted source. |
| 17 | Change control | s.28; ISO A.8.32; CC8.1 | `sikastack/billing` has no branch protection in the synthetic GitHub input. | Open | Protection that blocks force-push and deletion, and at least one approving review. |
| 18 | Processors | Act 843 s.29, s.30; SOC 2 CC9.2, P6.4 | No processor contract in the scenario. A payment or hosting provider is likely. | Open | A written contract covering confidentiality, security, and breach notice back to SikaStack. |
| 19 | Breach notice | Act 843 s.31; SOC 2 P6.6, CC7.4 | No procedure. Assumption. | Open | A procedure to notify the Commission and the data subject as soon as reasonably practicable. The Act text that was read does not set 72 hours. |
| 20 | Data-subject access | Act 843 s.32, s.33, s.35; SOC 2 P5.1 | No procedure. Assumption. | Open | Identity check, a record of requests, and a 40-day outer limit only after I confirm s.35(10) against the Gazette. |
| 21 | Quality of invoice data | Act 843 s.26; SOC 2 P7.1, PI1.3 | Not assessed. Invoicing can be personal data. | Open | A correction path. This is not a commission-engine audit. |
| 22 | SOC 2 or ISO certificate | Buyer question | None. Assumption, and none should be claimed. | Not a gap in the sense of a failed audit | A readiness plan. An attestation is a separate engagement with a practitioner. |

The synthetic evidence file records 14 failures and 1 pass across the 15 automated checks. That count belongs to the simulator. It is repeated here so the memo and the file stay consistent. It is not a measure of SikaStack Ltd, which does not exist.

Crosswalk rows: [act843-iso27001-soc2.md](../Project-09-Control-Crosswalk/act843-iso27001-soc2.md).
