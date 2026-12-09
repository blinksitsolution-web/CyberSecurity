# Practical IT audit: draft policies

Portfolio project 07. Original course label: YesYouCan CyberSecure Project 6, the group internship simulation. The brief is a group project. I filed the two policies below as my draft capstone. They are not a group submission, and I have no record of management approval.

## Overview

I drafted two policies, version 0.9, for the training systems in the brief: Microsoft 365 and the YESYOUCAN Adverse Platform (LMS and Finance). Each policy exists as markdown and as a PDF of the same version. I then compared the drafts with the topics the brief said the policies must cover.

Both covers say the same thing: draft, not approved, effective date not assigned, and not a policy of an employer. The controlled-document notice says the text does not establish historical audit criteria and is not evidence that a control operates.

The rest of the audit file the brief describes (planning memo, engagement letter, risk and control matrix, working papers, evidence package, audit report, and corrective-action plan) is not in this folder. Meeting links and passcodes from the brief are not stored here.

## Objective

Write the access-control policy and the financial application-control policy the brief required, so a later design test can see whether the draft would address the stated risks. I did not write them to be used as criteria for a test of operating effectiveness.

## Approach

YYC-ACP-001 covers Microsoft 365 and the Adverse Platform: requests and approvals, provisioning and removal, MFA, privileged access, passwords, lockout and session timeout, role-based access, and reviews. YYC-FIN-002 covers commission and fee configuration on the Adverse Platform Finance module: types, values, change approval, calculation, processor fees, reconciliation, and exceptions.

I compared each required topic with a section number and wrote down what is still missing. I tested no system. I claim no score.

## Key Findings

The drafts cover the topics the brief listed. They are still not audit criteria.

Access-control gaps:

- Approver roles are still placeholders.
- The 24-hour offboarding window is proposed, not approved.
- MFA exclusions have no owner and no attached record.
- No privileged-role export is included. A screenshot is not evidence for a period.
- The role-permission matrix is required and is not attached.
- Annex 2 proposes 12-character passwords and marks every technical value “Approve / revise”.
- Session settings (10 failures, a 15-minute lockout, and the two timeouts) are proposals.
- Quarterly and semiannual review frequencies are proposals.

Finance gaps:

- Annex 3, the rule register, is blank, so no commission type is approved.
- Annex 1 amounts are labelled illustrative. They are not rates.
- No change ticket, no processor agreement, and no monthly reconciliation are in the folder.
- The independent-calculation examples are illustrations.
- Exception fields are defined. No exception log is included.

The password-policy row in [automated-checks.csv](../Project-08-Control-Crosswalk/automated-checks.csv) asks for at least 14 characters on an AWS account. That number is not the 12-character proposal in Annex 2, and Annex 2 is not approved.

## Recommendations

Before either draft could be used as a criterion I would:

- Obtain the approval the cover still marks as pending, assign an effective date, and replace the placeholder owners.
- Complete Annex 2 (access) and Annex 3 (finance), or leave the design test as “criterion not set”.
- Attach the role matrix, a role export, and a real exception log before any operating-effectiveness test.
- Keep design and operating effectiveness apart. A test of design can ask whether an approved policy would address the risk. A test of operating effectiveness cannot conclude against a policy that is not effective.

## Challenges and Limitations

I can show that the draft text covers the brief’s topic list. I cannot show that anyone approved it, and I cannot test Microsoft 365 or the Adverse Platform from this folder. The planning memo, working papers, and audit report the brief also asks for are not here.

## Lessons Learned

This exercise helped me understand why a policy at version 0.9 with “Approve / revise” still on the annex is not an audit criterion. Coverage of a topic is not the same as an effective date.

## Skills Demonstrated

Drafting IT general controls and an IT application control for a stated audit area, labelling proposals that are not approved, and writing down why a draft policy cannot support a test of operating effectiveness.

## Project Files

- [policies/YYC-ACP-001-access-control-policy.md](policies/YYC-ACP-001-access-control-policy.md) — my draft access-control policy, version 0.9, not effective. The markdown follows the PDF.

[![YYC-ACP-001 access control policy – page 1 preview](assets/YYC-ACP-001-access-control-policy-preview.png)](policies/YYC-ACP-001-access-control-policy.pdf)

[📄 View the full PDF](policies/YYC-ACP-001-access-control-policy.pdf) — the same draft as a six-page PDF.

- [policies/YYC-FIN-002-financial-application-controls-policy.md](policies/YYC-FIN-002-financial-application-controls-policy.md) — my draft commission and fee policy, version 0.9, not effective. Annex 1 figures are illustrative.

[![YYC-FIN-002 financial application controls policy – page 1 preview](assets/YYC-FIN-002-financial-application-controls-policy-preview.png)](policies/YYC-FIN-002-financial-application-controls-policy.pdf)

[📄 View the full PDF](policies/YYC-FIN-002-financial-application-controls-policy.pdf) — the same draft as a six-page PDF.

- [policy-gap-assessment.md](policy-gap-assessment.md) — my topic-by-topic comparison of the drafts with the brief, and why they are not yet audit criteria.
