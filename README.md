# James Ackah-Blay

GRC and IT audit portfolio. The work maps SOC 2, ISO/IEC 27001:2022, and Ghana's Data Protection Act, 2012 (Act 843) to controls, reviews evidence, and sets out what a company should fix before an audit.

James Ackah-Blay is based in Aiyinasi, Ghana. The repository holds submitted coursework from two courses that are still in progress, plus three portfolio pieces written for GRC specialist practice. Group work is labelled as group work. Trinity Valley Health Partners, CloudPay, MediChart, SaaSCo, Adepa Logistics, YESYOUCAN's Adverse Platform, and SikaStack Ltd are training scenarios.

[![Lint and test](https://github.com/blinksitsolution-web/CyberSecurity/actions/workflows/lint-and-test.yml/badge.svg)](https://github.com/blinksitsolution-web/CyberSecurity/actions/workflows/lint-and-test.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue)](LICENSE)

## Contact

- Email: [jamesblay80@gmail.com](mailto:jamesblay80@gmail.com)
- LinkedIn: [linkedin.com/in/jamesackahblay](https://www.linkedin.com/in/jamesackahblay)

## Projects

Folders are numbered in course order. Maxim Nyansa weeks follow the bootcamp calendar. YesYouCan Project 4 sits at its November 2026 date. The capstone and the three later portfolio pieces close the list. Each project README keeps the original course name.

YesYouCan Project 4 is portfolio project 05. YesYouCan Project 5, Group 4, is portfolio project 04. They are different assignments.

| No. | Title | Frameworks | Type | Key deliverable |
| --- | --- | --- | --- | --- |
| 01 | [GRC practice lab](Project-01-GRC-Practice-Lab/) | NIST CSF 2.0, named as a mapping example | Individual. Maxim Nyansa Week 1 | [Write-up](Project-01-GRC-Practice-Lab/grc-practice-lab-control-register-mapping-and-lifecycle.pdf) |
| 02 | [Network lab](Project-02-Network-Lab/) | EXIN Cyber & IT Security Foundation topics 1.1 and 1.2, as practice | Individual. Maxim Nyansa Week 2 | [Lab notes](Project-02-Network-Lab/) |
| 03 | [CIS benchmark risk register](Project-03-CIS-Benchmark-Risk-Register/) | CIS Microsoft Windows 11 Benchmark, CIS Controls v8 | Group 4. Maxim Nyansa Week 3 | [Top 20 register](Project-03-CIS-Benchmark-Risk-Register/group-4-cis-cat-top-20-risk-register.xlsx) |
| 04 | [GRC virtual lab](Project-04-GRC-Virtual-Lab/) | Risk appetite, KRIs, and business impact analysis. ISO 27001 appears as a stated obligation in the demonstration data | Group 4. Maxim Nyansa Week 4 and YesYouCan Project 5 | [Report](Project-04-GRC-Virtual-Lab/project-5-group-4-grc-virtual-lab.pdf) |
| 05 | [System risk assessment](Project-05-System-Risk-Assessment/) | NIST SP 800-30, NIST SP 800-53, CIS Controls, NIST CSF 2.0, HIPAA | Individual. YesYouCan Project 4 | [Assessment](Project-05-System-Risk-Assessment/project-4-exchange-and-cisco-asa-risk-assessment.pdf) |
| 06 | [Cryptography](Project-06-Cryptography/) | Symmetric and asymmetric cryptography, hashing, and TLS | Individual. Maxim Nyansa Week 7 | [Questions](Project-06-Cryptography/cryptography-and-secure-web-qa/) and [assignment](Project-06-Cryptography/assignment-01-crypto-fundamentals/) |
| 07 | [AI governance policy](Project-07-AI-Governance-Policy/) | ISO/IEC 27001, 27002, 42001, and 23894; NIST AI RMF; NIST CSF | Coursework filed with Maxim Nyansa Week 11. The PDF does not name co-authors | [Policy](Project-07-AI-Governance-Policy/ai-use-governance-and-security-policy.pdf) |
| 08 | [Practical IT audit](Project-08-Practical-IT-Audit/) | IT general controls and IT application controls | Capstone. YesYouCan Project 6. The brief is a group project; the policies are draft capstone work | [YYC-ACP-001](Project-08-Practical-IT-Audit/policies/YYC-ACP-001-access-control-policy.md) and [YYC-FIN-002](Project-08-Practical-IT-Audit/policies/YYC-FIN-002-financial-application-controls-policy.md) |
| 09 | [Control crosswalk](Project-09-Control-Crosswalk/) | Act 843, ISO/IEC 27001:2022 Annex A, SOC 2 2017 Trust Services Criteria | Individual portfolio work | [Crosswalk](Project-09-Control-Crosswalk/act843-iso27001-soc2.md) |
| 10 | [Compliance as code](Project-10-Compliance-as-Code/) | The same three frameworks, as checks a system can run | Individual portfolio work | [Checks and hashed evidence](Project-10-Compliance-as-Code/) |
| 11 | [Audit readiness](Project-11-Audit-Readiness/) | Act 843, ISO/IEC 27001:2022, SOC 2 | Training scenario. SikaStack Ltd is fictional | [Advisory memo](Project-11-Audit-Readiness/advisory-memo.md) |

## Competencies

The pieces above are the work of a GRC specialist at a compliance-automation practice: turn a framework or a statute into a control, review the evidence, and advise before an audit.

- **SOC 2.** 2017 Trust Services Criteria are the SOC 2 column of the [crosswalk](Project-09-Control-Crosswalk/act843-iso27001-soc2.md) and of each automated check.
- **ISO/IEC 27001:2022.** Annex A identifiers sit on the same rows, including the draft capstone controls.
- **Ghana Act 843.** Key duties are cited by section, with the security duty at section 28 and purpose awareness at section 23. Section numbers still need a Gazette check before customer use.
- **Control mapping.** One YAML file is the source for the markdown table, the CSV extracts, and the checks.
- **Evidence review.** Each check writes JSON with a UTC timestamp and a SHA-256 hash. The Project 6 note states why a draft policy is not yet an audit criterion.
- **Audit readiness.** Project 11 is a gap assessment, an evidence request list, a test of design and a test of operating effectiveness, and a customer-style memo. The company is fictional, and the memo is not an audit opinion.
- **Compliance automation.** Project 10 runs fifteen AWS and GitHub checks against a synthetic account. Tests use moto and do not need cloud credentials.

## Tools

GRC Practice Lab, Cisco Packet Tracer, Wireshark, Python, pytest, boto3, moto, GitHub Actions, and Ruff. The Group 4 register was built from a CIS-CAT Pro Assessor export. That scan is group work.

## Certifications and training

Recorded here as already stated, and not re-checked for this revision:

- AWS Certified Solutions Architect – Associate
- AWS Certified Cloud Practitioner
- APIsec University courses, completed, with Credly badges

Training in progress. Neither course is a certification:

- Maxim Nyansa cybersecurity bootcamp, 12 weeks, 5 October–25 December 2026
- YesYouCan CyberSecure, February–December 2026

## Tests

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

[Lint and test](.github/workflows/lint-and-test.yml) installs the hashed pins in [requirements.lock](requirements.lock) and runs Ruff and pytest. It does not use cloud credentials.

## Licence

Code and portfolio text are under the [MIT Licence](LICENSE). Course PDFs remain coursework. ISO, AICPA, and CIS publications are not reproduced beyond short control labels.
