# SikaStack Ltd — audit-readiness exercise

Portfolio project 11. Original course label: none. This is a fictional training scenario written for the portfolio. SikaStack Ltd is not a client.

| | |
| --- | --- |
| Context | A portfolio exercise written for the kind of pre-audit conversation a GRC specialist has with a small software company. |
| Scope | A fictional company, one assumed AWS account, and one assumed GitHub repository. Microsoft 365, Entra ID, and a live audit are out of scope. |
| Method | The facts below are scenario assumptions. Technical gaps are rehearsed with the synthetic checks in [Project 10](../Project-10-Compliance-as-Code/). Nothing was observed in a customer account. |
| Frameworks | Data Protection Act, 2012 (Act 843), ISO/IEC 27001:2022 Annex A, and SOC 2 2017 Trust Services Criteria, using the [crosswalk](../Project-09-Control-Crosswalk/). |
| Deliverables | Gap assessment, evidence request list, test-of-design and test-of-operating-effectiveness plan, and an advisory memo. |
| Role | James Ackah-Blay, as the author of a training scenario. He is not engaged by SikaStack Ltd. SikaStack Ltd is not a client and is not a real company. |
| Outcome | A worked example of advice given before an audit, with the limits of the evidence stated in the memo. No certification, no registration, and no audit opinion is claimed. |

## Scenario assumptions

These sentences are invented so the pack has a concrete subject. They are not findings.

- SikaStack Ltd is a fictional Accra company with about 18 staff. It sells invoicing software to Ghanaian small businesses and processes customer contact details and invoice data.
- It has not registered with the Data Protection Commission.
- It has no SOC 2 report and no ISO/IEC 27001 certificate. A prospective buyer has asked what security evidence exists.
- The assumed technical state is the `gaps` profile of the compliance checks: root MFA off, no account password policy, a console user without MFA, an access key older than 90 days, `AdministratorAccess` on a user, S3 public access block and default encryption missing, no CloudTrail, SSH open to the internet, EBS encryption by default off, and no branch protection on `sikastack/billing`.
- The synthetic run of that profile is [sikastack-scenario-evidence.json](../Project-10-Compliance-as-Code/examples/sikastack-scenario-evidence.json). It is a rehearsal. The account number in the file is the simulator's account, not a real AWS account.

## Files

- [Gap assessment](gap-assessment.md)
- [Evidence request list](evidence-request-list.md)
- [ToD and ToE test plan](tod-toe-test-plan.md)
- [Advisory memo](advisory-memo.md)
