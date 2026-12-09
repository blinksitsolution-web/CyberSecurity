# Act 843, ISO/IEC 27001, and SOC 2 crosswalk

Portfolio project 08. Original course label: none. This is individual portfolio work I prepared after the coursework, not a numbered Maxim Nyansa or YesYouCan assignment.

## Overview

I mapped key duties in Ghana’s Data Protection Act, 2012 (Act 843) to ISO/IEC 27001:2022 Annex A and the 2017 Trust Services Criteria, then placed my draft capstone controls and fifteen check descriptions on the same map. The map is three CSV files in this folder. There is no separate source file and no rendered table beside them.

This is a portfolio working paper. It is not legal advice, not a Statement of Applicability, and not an audit opinion. It does not cover every section of the Act. The fifteen rows in the checks file are pass rules I wrote down. This repository does not include a program that runs them.

## Objective

Give the policies and the check descriptions one control map, with the Act section written down as I read it, and with the places that still need a Gazette check marked as such.

## Approach

I read the section numbers from the GhanaLII text of Act 843 as at 18 May 2012. Sections 17 and 28 to 31 were also visible in the Data Protection Commission’s public PDF. Where a public commentary numbers the eight principles as sections 17 to 24, I rejected that numbering: section 17 lists all eight principles in one section.

Short names in the sheets are labels for navigation. They are not quotations of ISO/IEC 27001 or of the AICPA criteria. The identifiers I used for SOC 2 are the 2017 criterion numbers. Points of focus were revised in 2022.

## Key Findings

From the text I recorded in [obligations.csv](obligations.csv):

- Section 23 requires the data subject to be made aware of the purpose of collection. It is not the security section.
- Section 28 is security measures. All fifteen check rows point at that section. They are examples of safeguards. They do not, by themselves, satisfy section 28.
- Section 31 is notification of a security compromise to the Commission and the data subject, as soon as reasonably practicable. The text I read does not state a 72-hour period.
- Section 35(10), as I read it, states a forty-day period for access. I need to confirm that subsection against the Gazette before I put it in a customer procedure.
- Section 58(1), as I read it, says a controller may appoint a data protection supervisor. It is not written as a duty on every controller.
- Sections 27(1), 46(3), 50, 53, 55, and 56 are the registration duties I used in the SikaStack memo. Section 50, as I read it, is renewal every two years. Section 55, as I read it, is fourteen days to notify changes. Those still need a Gazette check before customer use.

[policy-controls.csv](policy-controls.csv) points at draft YYC-ACP-001 and YYC-FIN-002 and says those drafts are version 0.9 and not effective. [automated-checks.csv](automated-checks.csv) has thirteen AWS rows and two GitHub rows. They do not test Microsoft 365 or the Adverse Platform.

## Recommendations

Before I use any of this with a customer:

- Confirm the Gazette text of every section I intend to quote, especially sections other than 17 and 28 to 31.
- Use the Commission’s current registration form. The Act is not the form.
- Check whether a SOC 2 report for that customer includes the privacy category. The common criteria alone do not cover the P-series rows.
- Re-check an Annex A identifier if a later amendment of ISO/IEC 27001 changes a control. I used the 2022 identifiers.
- Keep the policy rows marked as draft until YYC-ACP-001 and YYC-FIN-002 are approved.

## Challenges and Limitations

I read one public text of the Act and a Commission PDF for sections 17 and 28 to 31. That is not a Gazette check. The map is also not a full Statement of Applicability, and the catalogue names are labels, not quotations of ISO or the AICPA. The check sheet records pass rules. It is not evidence that a system met them.

## Lessons Learned

This exercise helped me understand why a commentary’s section numbering has to lose to the Act text. The eight principles sit together in section 17. They are not sections 17 to 24. Section 23 is purpose awareness. Section 28 is security. I keep that distinction in the map so a later check does not cite the wrong duty.

## Skills Demonstrated

Reading a statute section by section, refusing a commentary’s numbering when the Act text disagrees, and keeping the Act duties, the draft policy controls, and the check descriptions in separate sheets that still point at one another.

## Project Files

- [obligations.csv](obligations.csv) — 24 rows, one Act duty each, with the Annex A and 2017 Trust Services Criteria labels I used and the check identifiers that sit on section 28.
- [policy-controls.csv](policy-controls.csv) — 14 rows for the draft capstone controls in YYC-ACP-001 and YYC-FIN-002, version 0.9 and not effective, and the framework identifiers they sit against.
- [automated-checks.csv](automated-checks.csv) — 15 pass rules, 13 for AWS and 2 for GitHub, each mapped to Act 843 section 28, Annex A, and a 2017 Trust Services Criterion.
