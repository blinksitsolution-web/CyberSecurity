# James Ackah-Blay

GRC and IT audit portfolio. I map SOC 2, ISO/IEC 27001:2022, and Ghana's Data Protection Act, 2012 (Act 843) to controls, review evidence, and set out what a company should fix before an audit.

I am based in Aiyinasi, Ghana. This repository holds my submitted coursework from two courses that are still in progress, plus three portfolio pieces I wrote for GRC specialist practice. Group work is labelled as group work. Trinity Valley Health Partners, CloudPay, MediChart, SaaSCo, Adepa Logistics, YESYOUCAN's Adverse Platform, and SikaStack Ltd are training scenarios.

[![Link check](https://github.com/blinksitsolution-web/CyberSecurity/actions/workflows/lint-and-test.yml/badge.svg)](https://github.com/blinksitsolution-web/CyberSecurity/actions/workflows/lint-and-test.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue)](LICENSE)

## Contact

- Email: [jamesblay80@gmail.com](mailto:jamesblay80@gmail.com)
- LinkedIn: [linkedin.com/in/jamesackahblay](https://www.linkedin.com/in/jamesackahblay)

## Projects

Folders are numbered in course order. Maxim Nyansa weeks follow the bootcamp calendar. YesYouCan Project 4 sits at its November 2026 date. The capstone and the two later portfolio pieces close the list. Each project README keeps the original course name. I wrote them as lab notes: what I did, what I observed, and what I would change. Project 01 uses the lab sections for that exercise. The Group 4 virtual lab stays in the first person plural. The CIS benchmark register is my record as Team Lead of that Group 4 assessment.

YesYouCan Project 4 is portfolio project 05. YesYouCan Project 5, Group 4, is portfolio project 04. They are different assignments.

| No. | Title | What I did | Type | Key deliverable |
| --- | --- | --- | --- | --- |
| 01 | [GRC practice lab](Project-01-GRC-Practice-Lab/) | Dashboard counts of 12 risks, 35 controls, 4 treatments, and 6 lifecycle rows. Maturity average of those six scores is 1.67/5. NIST CSF 2.0 is named as a mapping example. | Individual. Maxim Nyansa Week 1 | [Write-up](Project-01-GRC-Practice-Lab/grc-practice-lab-control-register-mapping-and-lifecycle.pdf) |
| 02 | [Network lab](Project-02-Network-Lab/) | Lab notes for a Packet Tracer, Wireshark, and command-line session on the fictional Adepa Logistics network. Packet files are not in the folder. EXIN topics 1.1 and 1.2 are practice only. | Individual. Maxim Nyansa Week 2 | [Lab notes](Project-02-Network-Lab/) |
| 03 | [CIS Benchmark Risk Register – Windows 11 Security Assessment](Project-03-CIS-Benchmark-Risk-Register/) | I led the Group 4 assessment of MaximSvr001. I reviewed the CIS-CAT result, 84/416, and structured the top-20 register: 11 Critical at score 20, and 9 High (eight at 16, one at 15). | Team Lead of Group 4. Maxim Nyansa Week 3 | [Top 20 register](Project-03-CIS-Benchmark-Risk-Register/group-4-cis-cat-top-20-risk-register.xlsx) |
| 04 | [GRC virtual lab](Project-04-GRC-Virtual-Lab/) | Group 4 report on CloudPay, MediChart, and SaaSCo. Treatment completion is 0 percent, 10 percent, and 0 percent. CloudPay ransomware is scored 20 out of 25. | Group 4. Maxim Nyansa Week 4 and YesYouCan Project 5 | [Report](Project-04-GRC-Virtual-Lab/project-5-group-4-grc-virtual-lab.pdf) |
| 05 | [System risk assessment](Project-05-System-Risk-Assessment/) | Desk assessment of fictional Trinity Valley Health Partners. Exchange 2019 and an ASA 5516-X are both Critical at inherent level. The lab heatmap still shows 0 of 20 risks treated. | Individual. YesYouCan Project 4 | [Assessment](Project-05-System-Risk-Assessment/project-4-exchange-and-cisco-asa-risk-assessment.pdf) |
| 06 | [AI governance policy](Project-06-AI-Governance-Policy/) | Version 1.0 policy, effective 10 October 2026. Eight lifecycle stages, a 1–5 times 1–5 scale, and illustrative scores. The PDF does not name me. | Coursework filed with Maxim Nyansa Week 11 | [Policy](Project-06-AI-Governance-Policy/ai-use-governance-and-security-policy.pdf) |
| 07 | [Practical IT audit](Project-07-Practical-IT-Audit/) | Two draft policies, version 0.9, not effective. The gap note says they cover the brief’s topics and are not yet audit criteria. | Capstone. YesYouCan Project 6. The brief is a group project; the policies are my draft capstone work | [YYC-ACP-001](Project-07-Practical-IT-Audit/policies/YYC-ACP-001-access-control-policy.md) and [YYC-FIN-002](Project-07-Practical-IT-Audit/policies/YYC-FIN-002-financial-application-controls-policy.md) |
| 08 | [Control crosswalk](Project-08-Control-Crosswalk/) | Act 843 sections read from the GhanaLII text, mapped to ISO/IEC 27001:2022 Annex A and the SOC 2 2017 criteria, with the draft policy controls and fifteen check descriptions. | Individual portfolio work | [Obligations](Project-08-Control-Crosswalk/obligations.csv), [policy controls](Project-08-Control-Crosswalk/policy-controls.csv), and [check descriptions](Project-08-Control-Crosswalk/automated-checks.csv) |
| 09 | [Audit readiness](Project-09-Audit-Readiness/) | Gap list, evidence request, design and operating test plan, and a memo for fictional SikaStack Ltd. No customer account was tested. | Training scenario | [Advisory memo](Project-09-Audit-Readiness/advisory-memo.md) |

## Competencies

In these projects I turn a framework or a statute into a control, review the evidence, and advise before an audit.

- **SOC 2.** 2017 Trust Services Criteria are a column on the [obligations](Project-08-Control-Crosswalk/obligations.csv), [policy controls](Project-08-Control-Crosswalk/policy-controls.csv), and [check descriptions](Project-08-Control-Crosswalk/automated-checks.csv).
- **ISO/IEC 27001:2022.** Annex A identifiers sit on the same rows, including the draft capstone controls.
- **Ghana Act 843.** Key duties are cited by section, with the security duty at section 28 and purpose awareness at section 23. Section numbers still need a Gazette check before customer use.
- **Control mapping.** Three CSV files hold the Act duties, the draft policy controls, and the fifteen check descriptions.
- **Evidence review.** In Project 07 I set out why a draft policy is not yet an audit criterion. Project 09 keeps every evidence request marked not requested.
- **Audit readiness.** Project 09 is a gap assessment, an evidence request list, a test of design and a test of operating effectiveness, and a customer-style memo. The company is fictional, and the memo is not an audit opinion.

## Tools

GRC Practice Lab, Cisco Packet Tracer, Wireshark, CIS-CAT Pro Assessor, and GitHub Actions. I built the CIS benchmark register from a CIS-CAT Pro Assessor export for MaximSvr001. I led Group 4 on that assessment and kept Group 4 in the Assessor column.

## Certifications and training

I list these as already stated, and I have not re-checked them for this revision:

- AWS Certified Solutions Architect – Associate
- AWS Certified Cloud Practitioner
- APIsec University courses, completed, with Credly badges

Training in progress. Neither course is a certification:

- Maxim Nyansa cybersecurity bootcamp, 12 weeks, 5 October–25 December 2026
- YesYouCan CyberSecure, February–December 2026

## Tests

```bash
python3 tests/check_readme_links.py
```

[Link check](.github/workflows/lint-and-test.yml) runs that script on every push and pull request. It uses the Python standard library only. It does not install packages and it does not use cloud credentials.

## Licence

Code and portfolio text are under the [MIT Licence](LICENSE). Course PDFs remain coursework. ISO, AICPA, and CIS publications are not reproduced beyond short control labels.
