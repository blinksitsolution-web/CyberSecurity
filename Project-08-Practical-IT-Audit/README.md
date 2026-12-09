# Practical IT audit: draft policies

Portfolio project 08. Original course label: YesYouCan CyberSecure Project 6, the group internship simulation. The brief is a group project. The two policies below are filed as James Ackah-Blay’s draft capstone. They are not a group submission, and management approval is not recorded.

## Overview

Two draft policies, version 0.9, for the training systems in the brief: Microsoft 365 and the YESYOUCAN Adverse Platform (LMS and Finance). Each policy exists as markdown and as a PDF of the same version. A short gap note compares the drafts with the topics the brief said the policies must cover.

Both covers say the same thing: draft, not approved, effective date not assigned, and not a policy of an employer. The controlled-document notice says the text does not establish historical audit criteria and is not evidence that a control operates.

The rest of the audit file the brief describes (planning memo, engagement letter, risk and control matrix, working papers, evidence package, audit report, and corrective-action plan) is not in this folder. Meeting links and passcodes from the brief are not stored here.

## Objective

Write the access-control policy and the financial application-control policy the brief required, so a later design test can see whether the draft would address the stated risks. The drafts are not written to be used as criteria for a test of operating effectiveness.

## Approach

YYC-ACP-001 covers Microsoft 365 and the Adverse Platform: requests and approvals, provisioning and removal, MFA, privileged access, passwords, lockout and session timeout, role-based access, and reviews. YYC-FIN-002 covers commission and fee configuration on the Adverse Platform Finance module: types, values, change approval, calculation, processor fees, reconciliation, and exceptions.

The gap note compares each required topic with a section number and records what is still missing. No system was tested. No score is claimed.

## Key Findings

The gap note’s conclusion is that the drafts cover the topics the brief listed, and that they are still not audit criteria.

Access-control gaps recorded in the note:

- Approver roles are still placeholders.
- The 24-hour offboarding window is proposed, not approved.
- MFA exclusions have no owner and no attached record.
- No privileged-role export is included. The policy says a screenshot is not evidence for a period.
- The role-permission matrix is required and is not attached.
- Annex 2 proposes 12-character passwords and marks every technical value “Approve / revise”.
- Session settings (10 failures, a 15-minute lockout, and the two timeouts) are proposals.
- Quarterly and semiannual review frequencies are proposals.

Finance gaps recorded in the note:

- Annex 3, the rule register, is blank, so no commission type is approved.
- Annex 1 amounts are labelled illustrative. They are not rates.
- No change ticket, no processor agreement, and no monthly reconciliation are in the folder.
- The independent-calculation examples are illustrations.
- Exception fields are defined. No exception log is included.

The automated password check in Project 10 uses a different baseline (14 characters) for a synthetic AWS account. That number is not the 12-character proposal in Annex 2, and Annex 2 is not approved.

## Recommendations

From the gap note, before either draft could be used as a criterion:

- Obtain the approval the cover still marks as pending, assign an effective date, and replace the placeholder owners.
- Complete Annex 2 (access) and Annex 3 (finance), or leave the design test as “criterion not set”.
- Attach the role matrix, a role export, and a real exception log before any operating-effectiveness test.
- Keep design and operating effectiveness apart. A test of design can ask whether an approved policy would address the risk. A test of operating effectiveness cannot conclude against a policy that is not effective.

## Files

- [policies/YYC-ACP-001-access-control-policy.md](policies/YYC-ACP-001-access-control-policy.md) — draft access-control policy, version 0.9, not effective. The markdown follows the PDF.
- [policies/YYC-ACP-001-access-control-policy.pdf](policies/YYC-ACP-001-access-control-policy.pdf) — the same draft as a six-page PDF.
- [policies/YYC-FIN-002-financial-application-controls-policy.md](policies/YYC-FIN-002-financial-application-controls-policy.md) — draft commission and fee policy, version 0.9, not effective. Annex 1 figures are illustrative.
- [policies/YYC-FIN-002-financial-application-controls-policy.pdf](policies/YYC-FIN-002-financial-application-controls-policy.pdf) — the same draft as a six-page PDF.
- [policy-gap-assessment.md](policy-gap-assessment.md) — topic-by-topic comparison of the drafts with the brief, and the reason they are not yet audit criteria.

## Skills Demonstrated

Drafting IT general controls and an IT application control for a stated audit area, labelling proposals that are not approved, and writing down why a draft policy cannot support a test of operating effectiveness.
