# Evidence request list — SikaStack Ltd (fictional)

Training scenario. Nothing on this list has been requested from a person, and nothing has been received. The status of every line is **not requested**.

Period, if a real review were opened: the twelve months before the review date, or the life of the control if it is younger than that. Owners below are roles in the fictional company.

Hashing: if a file is later collected, store it unchanged and record SHA-256, the collection time in UTC, the source system, and the person who exported it. The compliance module already does that for its own JSON. A screenshot is a point in time. It does not show that a control operated across the period. That limit is also written into draft policy YYC-ACP-001 section 10.

| Ref | Request | Shows | Owner role | Sensitivity |
| --- | --- | --- | --- | --- |
| E-01 | Data Protection Commission registration certificate and the registered purposes | Act 843 s.27 and s.46 | Director | Low |
| E-02 | Privacy notice shown to customers, and where it is published | s.23, s.27(2), SOC 2 P1.1 | Product | Low |
| E-03 | Record of the ground used to process customer and invoice data | s.18, s.20, P2.1 | Director | Medium |
| E-04 | Retention schedule and a sample destruction or de-identification record | s.24, P4.2, P4.3 | Operations | Medium |
| E-05 | List of processors and the written contracts | s.29, s.30, CC9.2, P6.4 | Operations | High |
| E-06 | Breach procedure, including who notifies the Commission and the data subject | s.31, P6.6, CC7.4 | Director | Medium |
| E-07 | Access and correction procedure, and the log of any requests | s.32, s.33, s.35, P5.1 | Operations | High |
| E-08 | IAM account summary (`AccountMFAEnabled`, `AccountAccessKeysPresent`) | Root MFA and root keys, CC6.1 | Cloud administrator | High |
| E-09 | IAM password policy | CC6.1, ISO A.5.17 | Cloud administrator | Medium |
| E-10 | Credential report or equivalent: console users, MFA, access-key ages | CC6.1 | Cloud administrator | High |
| E-11 | Policies named `AdministratorAccess` and the users and groups attached | CC6.3, ISO A.8.2 | Cloud administrator | High |
| E-12 | Account and bucket Block Public Access settings for every bucket | CC6.6 | Cloud administrator | Medium |
| E-13 | Default encryption for every bucket, and EBS encryption by default in each region | ISO A.8.24 | Cloud administrator | Medium |
| E-14 | CloudTrail trail configuration and logging status, including log-file validation | CC7.2, ISO A.8.15 | Cloud administrator | Medium |
| E-15 | Security groups that allow port 22, with the source ranges | CC6.6 | Cloud administrator | Medium |
| E-16 | Branch protection on the default branch of `sikastack/billing` | CC8.1, ISO A.8.32 | Engineering | Medium |
| E-17 | A sample change: pull request, review, and merge, for one release in the period | CC8.1 test of operating effectiveness | Engineering | Medium |

Do not send passwords, secret keys, payment numbers, or full customer extracts. Redact personal data in samples. If item E-08 is produced by the portfolio module rather than by the company's own account, label it synthetic, as the files in [examples](../../compliance-as-code/examples/) already are.

Project 6 uses the same evidence habit for a different system. Its access-control policy asks for requests, approvals, MFA configuration, role reviews, and session settings, and it warns that a screenshot is not period evidence. See [YYC-ACP-001](../../yes-you-can-cybersecure/project-6-practical-it-audit/policies/YYC-ACP-001-access-control-policy.md).
