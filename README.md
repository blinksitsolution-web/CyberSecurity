# James Ackah-Blay — GRC portfolio

James Ackah-Blay is based in Aiyinasi, Ghana. This repository is his GRC and IT audit portfolio from two courses that are still in progress. Neither course is a certification.

- **Maxim Nyansa cybersecurity bootcamp** — 12 weeks, 5 October–25 December 2026
- **YesYouCan CyberSecure** — February–December 2026

Completed credentials already recorded in this portfolio, and not re-checked for this revision:

- AWS Certified Solutions Architect – Associate
- AWS Certified Cloud Practitioner
- APIsec University courses, completed, with Credly badges

**Email:** [jamesblay80@gmail.com](mailto:jamesblay80@gmail.com)  
**LinkedIn:** [linkedin.com/in/jamesackahblay](https://www.linkedin.com/in/jamesackahblay)

Trinity Valley Health Partners, CloudPay, MediChart, SaaSCo, Adepa Logistics, and SikaStack Ltd are training scenarios. YESYOUCAN in the Project 6 policies is the training provider's simulated environment, not an employer. Group work is labelled as group work. Draft policies are not described as approved.

## How to read this repository

| Folder | What it is |
| --- | --- |
| [yes-you-can-cybersecure](yes-you-can-cybersecure/) | Course projects. Project 4 is an individual risk assessment. Project 6 is the practical IT audit, including the two draft capstone policies. |
| [week-01-foundations](week-01-foundations/) through [week-12-incident-response-capstone](week-12-incident-response-capstone/) | Maxim Nyansa weeks. Several weeks have no submitted file. The pages say so. |
| [framework-crosswalk](framework-crosswalk/) | Act 843 mapped to ISO/IEC 27001:2022 Annex A and the SOC 2 2017 Trust Services Criteria, including the capstone policy controls. |
| [compliance-as-code](compliance-as-code/) | Fifteen AWS and GitHub checks, JSON evidence with a timestamp and SHA-256, tests, and a workflow that needs no secrets. |
| [audit-readiness](audit-readiness/) | A readiness pack for fictional SikaStack Ltd: gaps, an evidence request list, a test plan, and an advisory memo. |

## Names that are easy to mix up

| Label | What it actually is | Who |
| --- | --- | --- |
| Project 4 | Individual NIST SP 800-30 assessment of Microsoft Exchange Server 2019 and a Cisco ASA 5516-X, for fictional Trinity Valley Health Partners. Cover date November 2026. The report body cites sources accessed 2 November 2026. | James Ackah-Blay |
| Project 5, Group 4 | GRC virtual lab on the demonstration datasets CloudPay, MediChart, and SaaSCo. File date 30 October 2026. | Group 4. Individual sections are not split. |
| Group 4 CIS register | Top 20 risks from a CIS-CAT scan of Windows 11 host `MaximSvr001`, 21 October 2026. Not Exchange, and not the ASA. | Group 4 |
| Project 6 | Practical IT audit of the Adverse Platform and Microsoft 365. Policies YYC-ACP-001 and YYC-FIN-002 are draft version 0.9 and are not effective. | Drafts filed as James's capstone policy work. The brief itself is a group project. The rest of the audit file is not in this repository. |
| Week 12 | Maxim Nyansa incident-response week, 21–25 December 2026. Not started here. | — |
| AI policy | A 37-page policy, version 1.0, effective date on the document 10 October 2026, status Submission-Ready. The PDF names the author as Compliance / InfoSec. A copy of the same file was supplied under a name beginning "Group 4"; the document text does not say Group 4. | Filed as coursework James prepared. Co-authors, if any, are not named in the PDF. |

## What each project demonstrates

| Project | What it shows |
| --- | --- |
| [Project 4 risk assessment](yes-you-can-cybersecure/project-4-it-system-risk-assessment/) | NIST SP 800-30, a 5×5 score, and control references to NIST SP 800-53, CIS Controls, NIST CSF 2.0, and HIPAA. Twenty open risks. Highest score in the register is ASA-03 at 25. Residual scores are planned, not measured. |
| [Project 5, Group 4 lab](week-04-security-management/group-4-grc-virtual-lab/) | Risk appetite, KRIs, business impact analysis, a risk register, and treatment plans on demonstration data. Treatment completion in the group's tables is 0% for CloudPay and the enterprise portfolio, and 10% for MediChart. |
| [Group 4 CIS top 20](week-03-systems-and-hardening/group-4-cis-benchmark-top-20/) | Turning a benchmark export into a scored register with the setting and the GPO path. The sheet's note records 84 of 416 checks passed. |
| [Project 6 policies](yes-you-can-cybersecure/project-6-practical-it-audit/) | Draft access-control and commission-control policies mapped to six ITGC and ITAC areas, and an honest list of why they are not yet audit criteria. |
| [GRC practice lab](week-01-foundations/grc-practice-lab-control-lifecycle/) | Reading a control lifecycle: stage, maturity, owner, and review date. Six displayed scores average 1.67/5. |
| [AI governance policy](week-11-ai-soc-automation/ai-use-governance-and-security-policy/) | An AI use and security policy aligned, in its own section 33, to ISO/IEC 27001, 27002, 42001, and 23894, and to the NIST AI RMF. Scores in the appendix are illustrations. |
| [Cryptography coursework](week-07-cryptography/) | Written answers, and a Week 7 assignment with tests for a Caesar cipher and an ECB exercise. |
| [Network lab](week-02-tcp-ip-networking/packet-tracer-and-wireshark-network-lab/) | A `/26` plan, DHCP, an extended ACL, and how to read a capture. Packet files are not in the folder. |
| [Crosswalk](framework-crosswalk/) | Act 843 duties mapped to Annex A and SOC 2, with the capstone controls on the same map. |
| [Compliance checks](compliance-as-code/) | Checks a system can run, with hashed JSON evidence. |
| [SikaStack readiness pack](audit-readiness/sikastack-ltd/) | How to tell a company, before an audit, what is missing and what evidence to collect. The company is fictional. |

## Skills mapped to GRC specialist work

The work below is the work of turning SOC 2, ISO/IEC 27001:2022, and Act 843 into controls a system can check, reviewing the evidence, and advising before an audit. That is the work described for a GRC specialist at a compliance-automation company such as Afranta. This repository is not a claim of employment there, and it is not a claim of a completed customer audit.

| Skill | Where it is shown | Limit |
| --- | --- | --- |
| Map a legal duty to ISO and SOC 2 controls | [Crosswalk](framework-crosswalk/act843-iso27001-soc2.md) | Section numbers need a Gazette check before customer use. Not a Statement of Applicability. |
| Write a control a system can test | [Fifteen checks](compliance-as-code/) and the pass rules in the YAML | Synthetic accounts only. Not a production connector. |
| Produce hashed evidence | JSON bundles in [examples](compliance-as-code/examples/) | The hash covers the synthetic result. It does not make the account real. |
| Review whether a policy can be used as audit criteria | [Project 6 gap note](yes-you-can-cybersecure/project-6-practical-it-audit/policy-gap-assessment.md) | The policies are draft 0.9. |
| Plan a test of design and a test of operating effectiveness | [Test plan](audit-readiness/sikastack-ltd/tod-toe-test-plan.md) | Conclusions for Project 6 are blank. The SikaStack column is a rehearsal. |
| Ask for evidence before an audit | [Evidence request list](audit-readiness/sikastack-ltd/evidence-request-list.md) | Nothing was requested from a person. |
| Advise in writing | [Memo](audit-readiness/sikastack-ltd/advisory-memo.md) | Fictional company. Not legal advice. |
| Assess technology risk | [Project 4](yes-you-can-cybersecure/project-4-it-system-risk-assessment/) and the [Group 4 lab](week-04-security-management/group-4-grc-virtual-lab/) | Training scenarios. Group figures are the group's. |
| Read a control register | [Week 1 lab](week-01-foundations/grc-practice-lab-control-lifecycle/) | Dashboard counts, not a finished framework mapping. The write-up says the mapping screenshot is missing. |

## Week-by-week

| Week | Dates | Topic | In this repository |
| --- | --- | --- | --- |
| 1 | 5–9 Oct 2026 | Foundations | [GRC practice lab](week-01-foundations/grc-practice-lab-control-lifecycle/) |
| 2 | 12–16 Oct 2026 | TCP/IP | [Network lab](week-02-tcp-ip-networking/packet-tracer-and-wireshark-network-lab/) |
| 3 | 19–23 Oct 2026 | Systems and hardening | [Group 4 CIS top 20](week-03-systems-and-hardening/group-4-cis-benchmark-top-20/) |
| 4 | 26–30 Oct 2026 | Security management | [Group 4 GRC lab](week-04-security-management/group-4-grc-virtual-lab/) |
| 5 | 2–6 Nov 2026 | Application security | No deliverable filed |
| 6 | 9–13 Nov 2026 | Database security | No deliverable filed |
| 7 | 16–20 Nov 2026 | Cryptography | [Questions](week-07-cryptography/cryptography-and-secure-web-qa/) and [assignment](week-07-cryptography/assignment-01-crypto-fundamentals/) |
| 8 | 23–27 Nov 2026 | Identity and access | No deliverable filed |
| 9 | 30 Nov–4 Dec 2026 | Cloud security | No deliverable filed |
| 10 | 7–11 Dec 2026 | Vulnerability assessment | No deliverable filed |
| 11 | 14–18 Dec 2026 | AI and automation | [AI policy](week-11-ai-soc-automation/ai-use-governance-and-security-policy/), written in October and filed with this topic |
| 12 | 21–25 Dec 2026 | Incident response | Not started. The YesYouCan capstone policies are [Project 6](yes-you-can-cybersecure/project-6-practical-it-audit/), which is a different course. |

## Run the tests

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

The workflow [`.github/workflows/lint-and-test.yml`](.github/workflows/lint-and-test.yml) installs the hashed pins in [`requirements.lock`](requirements.lock) and runs Ruff and pytest. It does not use cloud credentials. `requirements.txt` is the same direct set for a local install.

## Licence

Code and portfolio text in this repository are under the [MIT Licence](LICENSE). The course PDFs remain coursework artefacts. ISO, AICPA, and CIS publications are not reproduced beyond short control labels.
