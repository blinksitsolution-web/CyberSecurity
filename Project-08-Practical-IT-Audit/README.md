# Project 6 — Practical IT audit (training simulation)

Portfolio project 08. Original course label: YesYouCan CyberSecure Project 6, Practical IT Audit. The brief is a group project. The policies below are filed as James Ackah-Blay's draft capstone work.

| | |
| --- | --- |
| Context | YesYouCan CyberSecure internship project, Practical IT Audit, dated in the brief as due 8 December 2026. The organisation in the scenario is the training provider's own simulated environment. |
| Scope | Two training systems: the YESYOUCAN Adverse Platform (learning and finance) and Microsoft 365. Six controls: three Microsoft 365 IT general controls, two Adverse Platform IT general controls, and one IT application control. |
| Method | Risk-based IT audit as set in the brief: planning, walkthrough, test of design, test of operating effectiveness, evidence, reporting, and remediation follow-up. A screenshot alone is not a conclusion. |
| Frameworks | IT general controls and IT application controls. The brief does not require an ISO or SOC 2 opinion. The [crosswalk](../Project-09-Control-Crosswalk/) later maps these policy controls to Act 843, ISO/IEC 27001:2022 Annex A, and the 2017 Trust Services Criteria. |
| Deliverables in this folder | Draft policies YYC-ACP-001 and YYC-FIN-002, version 0.9, in PDF and markdown, and a coverage note against the brief. |
| Role | James Ackah-Blay. The brief assigns the project to a group and splits GRC and IT audit duties. The policies are filed as his draft capstone work. They are not described as a group-approved submission, because no approval record is in the repository. |
| Outcome | The drafts cover the topics the brief lists. They are not effective. The rest of the audit file (planning memorandum, risk and control matrix, working papers, report) is not in this repository. No test result and no grade is claimed. |

YESYOUCAN CyberSecure LLC in these documents is the training scenario. It is not an employer, and the policies are not evidence that the platform meets the requirements.

## Controls named in the brief

| Control | System | What the brief says to test |
| --- | --- | --- |
| M365-ITGC-01 User access provisioning and deprovisioning | Microsoft 365 | Approval, creation, change, disablement, and removal. |
| M365-ITGC-02 Multifactor authentication | Microsoft 365 | Configuration and enforcement for the accounts in scope. |
| M365-ITGC-03 Privileged access management | Microsoft 365 | Whether Global Administrator and other privileged roles are authorized and restricted. |
| ADV-ITGC-01 Authentication and session security | Adverse Platform | Session timeout, login attempts, lockout, passwords, and MFA. |
| ADV-ITGC-02 Role-based access control | Adverse Platform | Whether administrators, instructors, students, and other users match their roles. |
| ADV-ITAC-01 Commission configuration and calculation | Adverse Platform | Whether type, rate, and calculations follow approved business requirements. |

## Files

- [YYC-ACP-001 markdown](policies/YYC-ACP-001-access-control-policy.md) and [PDF](policies/YYC-ACP-001-access-control-policy.pdf)
- [YYC-FIN-002 markdown](policies/YYC-FIN-002-financial-application-controls-policy.md) and [PDF](policies/YYC-FIN-002-financial-application-controls-policy.pdf)
- [Policy gap assessment](policy-gap-assessment.md)
- [Test of design and test of operating effectiveness template](../Project-11-Audit-Readiness/tod-toe-test-plan.md), which uses these six controls and leaves the conclusions blank

The instructor brief contained Zoom meeting links and passcodes. They are omitted on purpose.
