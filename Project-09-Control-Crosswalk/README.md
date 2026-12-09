# Act 843, ISO/IEC 27001, and SOC 2 crosswalk

Portfolio project 09. Original course label: none. This is individual portfolio work I prepared after the coursework, not a numbered Maxim Nyansa or YesYouCan assignment.

## Overview

I mapped key duties in Ghana’s Data Protection Act, 2012 (Act 843) to ISO/IEC 27001:2022 Annex A and the 2017 Trust Services Criteria, then placed my draft capstone controls and the fifteen automated checks on the same map. `crosswalk.yaml` is the source. The markdown table and the CSV files are rendered from it. The checks in Project 10 load this file at runtime, and the tests fail if a check identifier or a catalogue identifier is missing.

This is a portfolio working paper. It is not legal advice, not a Statement of Applicability, and not an audit opinion. It does not cover every section of the Act.

## Objective

Give the policies and the automated checks one control map, with the Act section written down as I read it, and with the places that still need a Gazette check marked as such.

## Approach

I read the section numbers from the GhanaLII text of Act 843 as at 18 May 2012. Sections 17 and 28 to 31 were also visible in the Data Protection Commission’s public PDF. Where a public commentary numbers the eight principles as sections 17 to 24, I rejected that numbering: section 17 lists all eight principles in one section.

Short names in the YAML catalogues are labels for navigation. They are not quotations of ISO/IEC 27001 or of the AICPA criteria. The identifiers I used for SOC 2 are the 2017 criterion numbers. Points of focus were revised in 2022.

Regenerate the tables after a YAML edit:

```bash
python3 Project-09-Control-Crosswalk/render_crosswalk.py
```

## Key Findings

From the text I read:

- Section 23 requires the data subject to be made aware of the purpose of collection. It is not the security section.
- Section 28 is security measures.
- Section 31 is notification of a security compromise to the Commission and the data subject, as soon as reasonably practicable. The text I read does not state a 72-hour period.
- Section 35(10), as I read it, states a forty-day period for access. I need to confirm that subsection against the Gazette before I put it in a customer procedure.
- Section 58(1), as I read it, says a controller may appoint a data protection supervisor. It is not written as a duty on every controller.
- Sections 27(1), 46(3), 50, 53, 55, and 56 are the registration duties I used in the SikaStack memo. Section 50, as I read it, is renewal every two years. Section 55, as I read it, is fourteen days to notify changes. Those still need a Gazette check before customer use.

The policy rows point at draft YYC-ACP-001 and YYC-FIN-002 and say those drafts are version 0.9 and not effective. The fifteen check rows are the AWS and GitHub checks. They do not test Microsoft 365 or the Adverse Platform.

## Recommendations

Before I use any of this with a customer:

- Confirm the Gazette text of every section I intend to quote, especially sections other than 17 and 28 to 31.
- Use the Commission’s current registration form. The Act is not the form.
- Check whether a SOC 2 report for that customer includes the privacy category. The common criteria alone do not cover the P-series rows.
- Re-check an Annex A identifier if a later amendment of ISO/IEC 27001 changes a control. I used the 2022 identifiers.
- Keep the policy rows marked as draft until YYC-ACP-001 and YYC-FIN-002 are approved.

## Challenges and Limitations

I read one public text of the Act and a Commission PDF for sections 17 and 28 to 31. That is not a Gazette check. The map is also not a full Statement of Applicability, and the catalogue names are labels, not quotations of ISO or the AICPA.

## Lessons Learned

This exercise helped me understand why a commentary’s section numbering has to lose to the Act text. The eight principles sit together in section 17. They are not sections 17 to 24. Section 23 is purpose awareness. Section 28 is security. I keep that distinction in the map so a later check does not cite the wrong duty.

## Skills Demonstrated

Reading a statute section by section, refusing a commentary’s numbering when the Act text disagrees, and keeping one YAML file as the source for the table, the extracts, and the checks.

## Project Files

- [crosswalk.yaml](crosswalk.yaml) — the source map: Act sections, Annex A identifiers, 2017 Trust Services Criteria, policy controls, and the fifteen checks.
- [act843-iso27001-soc2.md](act843-iso27001-soc2.md) — the same map as a readable table, plus how I read the sections.
- [obligations.csv](obligations.csv) — one row per Act duty in the map.
- [policy-controls.csv](policy-controls.csv) — the draft capstone controls and the framework identifiers they sit against.
- [automated-checks.csv](automated-checks.csv) — the fifteen checks and their pass rules.
- [render_crosswalk.py](render_crosswalk.py) — regenerates the markdown and CSV files from the YAML.
