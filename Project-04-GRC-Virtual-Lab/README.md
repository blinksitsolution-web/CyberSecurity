# Group GRC virtual lab

Portfolio project 04. Original course label: Maxim Nyansa Week 4 and YesYouCan CyberSecure Project 5, Group 4, October 2026.

## Overview

Group 4’s report, titled “Project 5 – Group GRC Virtual Lab Work (Group 4)”, is a 70-page assessment of three demonstration datasets in the GRC Practice Lab. The file properties name the author as Group 4. James Ackah-Blay is a member of that group. The report is written as “we” and does not name individual authors or divide sections by person, so this page does not assign any finding to him.

The report says the results are demonstration findings, not independent audits of real organisations. CloudPay, MediChart, and the enterprise portfolio (described in the coursework as SaaSCo) are the three demonstrations.

## Objective

The report lists eight objectives: document risk appetite, configure key risk indicators, run a business impact analysis, assess a risk register on likelihood and impact, write treatment plans using the four treatment strategies, assess cloud risk on AWS, Azure, Google Cloud, and multi-cloud, see how those pieces support decisions, and note what still needs improvement.

## Approach

For each dataset the group loaded the demo, reviewed what was already there, added appetite statements, KRIs, risks, treatments, and cloud scenarios, and read the dashboards. They also wrote a business impact analysis for three CloudPay processes. The report says the assessment uses the information displayed in the lab and the configurations entered during the exercise.

## Key Findings

Comparative figures stated in section 5 of the report:

| Metric | CloudPay | MediChart | Enterprise portfolio |
| --- | --- | --- | --- |
| Risk appetite statements | 8 (5 board-approved) | 9 (all board-approved) | 21 (approval not specified) |
| KRIs (healthy / warning / breached) | 7 (3 / 3 / 1) | 8 (3 / 4 / 1) | 21 (18 / 1 / 2) |
| Risks | 15: 1 Critical, 8 High, 6 Medium, 0 Low | 16: 1 Critical, 6 High, 8 Medium, 1 Low | 21, all Open; 20 recorded as High or Medium (95.2 percent) |
| Treatment plans | 9: 0 complete, 4 in progress, 5 planned (0 percent) | 10: 1 complete, 6 in progress, 3 planned (10 percent) | 21: 0 complete, 12 in progress, 9 planned (0 percent) |
| Cloud scenarios | 12: 3 Critical, 7 High, 2 Medium, 1 mitigated | 12: 4 Critical, 5 High, 3 Medium, 3 mitigated | 21, all High or Critical, 0 mitigated |

CloudPay’s highest stated risk is ransomware at 20 out of 25. The KRI dashboard showed two critical vulnerabilities unremediated beyond seven days. MediChart’s most significant stated concern is cloud backup failure that would stop recovery of the electronic health record platform inside the required recovery time; that treatment was still Planned.

The CloudPay business impact analysis in the report:

| Process | Criticality | RTO | RPO | MTPD |
| --- | --- | --- | --- | --- |
| Payment Processing | Critical | 1 hour | 1 hour | 4 hours |
| Merchant Portal and Customer Access | High | 4 hours | 2 hours | 12 hours |
| Corporate Communication and Collaboration | Medium | 4 hours | 4 hours | 20 hours |

Payment Processing dependencies named in the report are AWS, Stripe, the Cardholder Data Vault, and the Fraud Detection ML Pipeline. The report says a one-hour RTO should line up with operational appetite, and that a successful backup report is not the same as a tested restore.

The conclusion in the report is that documentation of appetite, risks, and treatments did not by itself reduce exposure, because completion stayed at 0 percent for CloudPay and the enterprise portfolio and at 10 percent for MediChart.

## Recommendations

Section 8 of the report recommends:

- Consolidate overlapping appetite statements, approve the ones still pending, and give each statement a measurable tolerance.
- Add KRIs for payment availability, vendor risk, privacy, and backup performance; review breached indicators; name an owner; and set an escalation path for Warning and Breached.
- Align recovery objectives with appetite, test restores, and assess third-party recovery.
- Give every risk an owner, separate inherent from residual risk, and reassess when controls change.
- Put deadlines and evidence on Critical and High treatments, and reassess residual risk after implementation.
- Apply least privilege and MFA, block public storage, centralise cloud logging, and use a common baseline across providers.
- Report risks above appetite, breached KRIs, overdue treatments, continuity readiness, and cloud exposure to management.

## Files

- [project-5-group-4-grc-virtual-lab.pdf](project-5-group-4-grc-virtual-lab.pdf) — Group 4’s 70-page lab report covering CloudPay, MediChart, and the enterprise portfolio, including the comparison tables and the CloudPay business impact analysis.

## Skills Demonstrated

Working a GRC platform across appetite, indicators, a business impact analysis, a register, treatments, and cloud scenarios, and comparing three demonstrations on the same measures, including treatment completion.
