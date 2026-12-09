# Policy gap assessment: YYC-ACP-001 and YYC-FIN-002

| | |
| --- | --- |
| Context | YesYouCan CyberSecure Project 6, a group internship simulation. The systems in the brief are the YESYOUCAN Adverse Platform and Microsoft 365. Both are training systems. |
| Scope | Whether draft version 0.9 of the two policies covers the topics the brief says the policies must address, and whether an auditor could yet use them as criteria. |
| Method | Compare the draft text with the brief's required policy topics. No system was tested. No score is claimed. |
| Role | James Ackah-Blay. These drafts are filed as his capstone policy work. The brief makes policy review a group task with a simulated management approval. That approval is not recorded here, and this note is not a group submission. |
| Outcome | The drafts cover the required topics. They are not effective, so they are not yet audit criteria. |

## What the brief asked the policies to cover

Access control, across Microsoft 365 and the Adverse Platform where applicable:

1. User access requests and approvals.
2. User provisioning, modification, and deprovisioning.
3. Multifactor authentication.
4. Privileged access management.
5. Role-based access control.
6. Password and authentication requirements.
7. Session timeout and account lockout.
8. Periodic access reviews and monitoring.

Financial application controls:

1. Platform commission configuration.
2. Commission types: percentage-based and fixed-amount.
3. Commission values and approved rates.
4. Authorization of financial configuration changes.
5. Automated commission calculation accuracy.
6. Payment processor fees, where applicable.
7. Transaction monitoring and reconciliation.
8. Financial control exceptions and remediation.

## Coverage

| Required topic | Where the draft addresses it | Remaining gap |
| --- | --- | --- |
| Access requests and approvals | YYC-ACP-001 sections 4 and 5.1 | Approver roles are still placeholders. |
| Provisioning, modification, deprovisioning | Sections 5.1 and 5.2 | The 24-hour offboarding window is proposed, not approved. |
| MFA | Section 6, and section 8.1 for the Adverse Platform | Exclusions need an owner and a record. None is attached. |
| Privileged access | Section 7 | No role export is included. The policy correctly says a screenshot is not period evidence. |
| RBAC | Section 9 | The role-permission matrix is required and is not attached. |
| Passwords | Section 8.1 | 12 characters is a proposal in Annex 2. |
| Session timeout and lockout | Sections 8.2 and 8.3 | 10 failures, 15 minutes, and the two timeouts are proposals. |
| Access reviews and monitoring | Sections 5.3 and 10 | Quarterly and semiannual frequencies are proposals. |
| Commission configuration | YYC-FIN-002 sections 5 and 7 | Annex 3, the rule register, is blank. |
| Commission type | Sections 5 and 6 | No approved type exists until Annex 3 is completed. |
| Commission values | Sections 5 and 7 | Annex 1 figures are labelled illustrative. They are not rates. |
| Authorization of changes | Sections 4 and 8 | No change ticket is included. The rule is written; it is not operated. |
| Calculation accuracy | Sections 6, 9 and 10 | The independent-calculation examples are illustrations. |
| Processor fees | Sections 5, 7 and 10 | No processor agreement is attached. |
| Reconciliation | Section 10 | Monthly reconciliation is required. No reconciliation is in this folder. |
| Exceptions and remediation | Section 12, and section 11 of the access policy | The exception fields are defined. No exception log is included. |

## Why these drafts are not audit criteria yet

The brief says the IT audit team uses the approved and effective policies. Both documents say the opposite on their own covers:

- Status is draft, version 0.9.
- Effective date is not assigned.
- Approval is pending.
- Annex 2 of the access policy marks every technical value "Approve / revise".
- Annex 3 of the finance policy is unfilled.
- The controlled-document notice says the text does not establish historical audit criteria and is not evidence that a control operates.

A test of design can ask whether a future approved policy would address the risk. A test of operating effectiveness cannot conclude against a policy that is not effective. The [test-plan template](../../audit-readiness/sikastack-ltd/tod-toe-test-plan.md) leaves those conclusions blank for that reason.

## What this folder does not contain

The brief also asks for an audit planning memorandum, an engagement letter, a kickoff record, a validated risk and control matrix, working papers, an evidence package, an audit report, a corrective-action plan, and GRC Practice Lab screenshots. Those are not in this repository. No grade is stated. The instructor brief distributed meeting links and passcodes for the training groups. Those secrets are not stored here.
