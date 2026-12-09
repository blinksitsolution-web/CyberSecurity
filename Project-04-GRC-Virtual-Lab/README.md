# Group GRC virtual lab

Portfolio project 04. Original course label: Maxim Nyansa Week 4 and YesYouCan CyberSecure Project 5, Group 4, October 2026.

## Overview

Our group assessed three demonstration datasets in the GRC Practice Lab and wrote the report titled “Project 5 – Group GRC Virtual Lab Work (Group 4)”. The file properties list Group 4. I am a member of that group. The report uses “we” and does not split sections by person, so I do not assign any finding to myself.

CloudPay, MediChart, and SaaSCo (the enterprise portfolio) are demonstrations. We treated the results as lab findings, not as audits of real organisations.

## Objective

We set eight objectives: document risk appetite, configure key risk indicators, run a business impact analysis, assess a risk register on likelihood and impact, write treatment plans using the four treatment strategies, assess cloud risk on AWS, Azure, Google Cloud, and multi-cloud, see how those pieces support decisions, and note what still needs improvement.

## Approach

For each dataset we loaded the demo, reviewed what was already there, added appetite statements, KRIs, risks, treatments, and cloud scenarios, and read the dashboards. We also wrote a business impact analysis for three CloudPay processes. The figures below are what the lab showed and what we entered during the exercise.

## Key Findings

| Metric | CloudPay | MediChart | Enterprise portfolio (SaaSCo) |
| --- | --- | --- | --- |
| Risk appetite statements | 8 (5 board-approved) | 9 (all board-approved) | 21 (approval not specified) |
| KRIs (healthy / warning / breached) | 7 (3 / 3 / 1) | 8 (3 / 4 / 1) | 21 (18 / 1 / 2) |
| Risks | 15: 1 Critical, 8 High, 6 Medium, 0 Low | 16: 1 Critical, 6 High, 8 Medium, 1 Low | 21, all Open; 20 recorded as High or Medium (95.2 percent) |
| Treatment plans | 9: 0 complete, 4 in progress, 5 planned (0 percent) | 10: 1 complete, 6 in progress, 3 planned (10 percent) | 21: 0 complete, 12 in progress, 9 planned (0 percent) |
| Cloud scenarios | 12: 3 Critical, 7 High, 2 Medium, 1 mitigated | 12: 4 Critical, 5 High, 3 Medium, 3 mitigated | 21, all High or Critical, 0 mitigated |

CloudPay’s highest risk was ransomware at 20 out of 25. The KRI dashboard showed two critical vulnerabilities unremediated beyond seven days. MediChart’s sharpest concern was cloud backup failure that would stop recovery of the electronic health record platform inside the required recovery time. That treatment was still Planned.

Our CloudPay business impact analysis:

| Process | Criticality | RTO | RPO | MTPD |
| --- | --- | --- | --- | --- |
| Payment Processing | Critical | 1 hour | 1 hour | 4 hours |
| Merchant Portal and Customer Access | High | 4 hours | 2 hours | 12 hours |
| Corporate Communication and Collaboration | Medium | 4 hours | 4 hours | 20 hours |

Payment Processing depends on AWS, Stripe, the Cardholder Data Vault, and the Fraud Detection ML Pipeline. A one-hour RTO has to line up with operational appetite. A successful backup report is not the same as a tested restore.

My analysis of the three dashboards is that a populated register did not reduce exposure. Completion stayed at 0 percent for CloudPay and the enterprise portfolio and at 10 percent for MediChart.

## Recommendations

From those findings we recommend:

- Consolidate overlapping appetite statements, approve the ones still pending, and give each statement a measurable tolerance.
- Add KRIs for payment availability, vendor risk, privacy, and backup performance; review breached indicators; name an owner; and set an escalation path for Warning and Breached.
- Align recovery objectives with appetite, test restores, and assess third-party recovery.
- Give every risk an owner, separate inherent from residual risk, and reassess when controls change.
- Put deadlines and evidence on Critical and High treatments, and reassess residual risk after implementation.
- Apply least privilege and MFA, block public storage, centralise cloud logging, and use a common baseline across providers.
- Show management the risks above appetite, breached KRIs, overdue treatments, continuity readiness, and cloud exposure.

## Challenges and Limitations

We could compare the three demos on the same measures. We could not treat the numbers as an audit of CloudPay, MediChart, or SaaSCo. They are demonstration data. The report also does not say which of us entered which row, so I do not claim a personal subset of the findings.

## Lessons Learned

This exercise helped us see that GRC effectiveness is not the number of appetite statements, risks, or treatment plans. CloudPay had nine treatment plans and a completion rate of 0 percent. The gap between identifying a risk and finishing the treatment was the result that mattered.

## Skills Demonstrated

Working a GRC platform across appetite, indicators, a business impact analysis, a register, treatments, and cloud scenarios, and comparing three demonstrations on the same measures, including treatment completion.

## Project Files

[![Group 4 GRC virtual lab – page 1 preview](assets/project-5-group-4-grc-virtual-lab-preview.png)](project-5-group-4-grc-virtual-lab.pdf)

[📄 View the full PDF](project-5-group-4-grc-virtual-lab.pdf) — our 70-page lab report on CloudPay, MediChart, and SaaSCo, including the comparison tables and the CloudPay business impact analysis.
