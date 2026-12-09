# Framework crosswalk

Portfolio project 09. Original course label: none. This is individual portfolio work prepared after the coursework, not a numbered Maxim Nyansa or YesYouCan assignment.

| | |
| --- | --- |
| Context | Portfolio working paper. It is the control map that was missing from the coursework: Act 843 next to ISO/IEC 27001:2022 and SOC 2. |
| Scope | Key duties of Ghana's Data Protection Act, 2012 (Act 843), the draft controls in YYC-ACP-001 and YYC-FIN-002, and the fifteen automated checks. It is not a full Statement of Applicability and it does not cover every section of the Act. |
| Method | Read the Act text, record the section, and map it to Annex A and the 2017 Trust Services Criteria. Where a public commentary numbers the eight principles as sections 17 to 24, that numbering was rejected. |
| Frameworks | Act 843; ISO/IEC 27001:2022 Annex A; AICPA TSP Section 100, 2017 Trust Services Criteria. |
| Deliverables | [crosswalk.yaml](crosswalk.yaml), [obligations.csv](obligations.csv), [policy-controls.csv](policy-controls.csv), [automated-checks.csv](automated-checks.csv), and [act843-iso27001-soc2.md](act843-iso27001-soc2.md). |
| Role | James Ackah-Blay. Individual portfolio work, prepared after the coursework. Not a client deliverable. |
| Outcome | A single source the checks load at runtime. The Python tests fail if a check identifier, an Annex A identifier, or a Trust Services Criterion identifier is not in this file. |

Regenerate the tables after a YAML edit:

```bash
python3 Project-09-Control-Crosswalk/render_crosswalk.py
```

## How the section numbers were read

The rows were read from the GhanaLII text of Act 843 as at 18 May 2012. Sections 17 and 28 to 31 were also visible in the Data Protection Commission's public PDF. The verification column in the CSV records that.

Section 17 lists all eight principles in one section. It does not create eight following sections. In the text that was read:

- Section 23 requires the data subject to be made aware of the purpose of collection. It is not the security section.
- Section 28 is security measures, including identifying risk, keeping safeguards, verifying them, and updating them.
- Section 31 is notification of a security compromise to the Commission and the data subject, as soon as reasonably practicable. No 72-hour period appears in that text.
- Section 35(10) states a forty-day period for access. Confirm the subsection against the Gazette before putting it in a customer procedure.
- Section 58(1) says a controller may appoint a data protection supervisor. It is not written as a universal duty.
- Sections 27(1), 46(3), 50, 53, 55 and 56 are the registration duties used in the SikaStack memo. Confirm them against the Gazette before citing them to a customer.

Short names in the YAML catalogues are labels for navigation. They are not quotations of ISO/IEC 27001 or of the AICPA criteria. Points of focus in the 2017 criteria were revised in 2022. The identifiers used here are the 2017 criterion numbers.

## What James should confirm before using this with a customer

1. The Gazette text of every section he intends to quote, especially sections he has not compared with the Data Protection Commission PDF (everything except 17 and 28 to 31).
2. The Commission's current registration form, fee, and renewal practice. The Act is not the form.
3. Whether a SOC 2 report for that customer uses the privacy category. The common criteria alone do not cover the P-series rows.
4. The Annex A identifier if a later amendment of ISO/IEC 27001 changes a control. The 2022 identifiers were used.
5. That draft policies YYC-ACP-001 and YYC-FIN-002 are still version 0.9 and not effective. The policy rows say so. Act 843 is linked to them only where the control is the kind of safeguard the section describes, and only when the records are personal data.

The checks do not test Microsoft 365 or the Adverse Platform. They test an AWS account and a GitHub branch-protection document for the same class of control.
