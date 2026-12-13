# Group GRC virtual lab

Portfolio project 04. Course title on the report: Project 5 – Group GRC Virtual Lab Work (Group 4). Filed here as Maxim Nyansa Week 4 and YesYouCan Project 5. File properties list the author as Group 4.

## Problem

Use the GRC Practice Lab on three demonstration datasets and compare appetite, indicators, a business impact analysis, the risk register, treatments, and cloud scenarios.

## Scope

Group 4 report, 70 pages. The report uses “we” and does not split sections by person, so I do not assign any finding to myself. CloudPay, MediChart, and SaaSCo are demonstrations, not audits of real organisations.

Twenty-four captions in the PDF still read `SCREENSHOT PLACEHOLDER`. Those captions are not captured screens. The figures below are the numbers written in the report text.

## Method

For each demo the group loaded the dataset, reviewed what was already there, added appetite statements, KRIs, risks, treatments, and cloud scenarios, and read the dashboards. The group also wrote a business impact analysis for three CloudPay processes.

## Frameworks

The lab modules are risk appetite, key risk indicators, business impact analysis (RTO, RPO, MTPD), a likelihood-and-impact register, the four treatment strategies, and cloud scenarios on AWS, Azure, Google Cloud, and multi-cloud. The narrative refers to HIPAA for MediChart and to cardholder data for CloudPay. It is not a control mapping to ISO/IEC 27001 or SOC 2.

## Key findings

| Metric | CloudPay | MediChart | Enterprise portfolio (SaaSCo) |
| --- | --- | --- | --- |
| Risk appetite statements | 8 (5 board-approved) | 9 (all board-approved) | 21 (approval not specified) |
| KRIs (healthy / warning / breached) | 7 (3 / 3 / 1) | 8 (3 / 4 / 1) | 21 (18 / 1 / 2) |
| Risks | 15: 1 Critical, 8 High, 6 Medium, 0 Low | 16: 1 Critical, 6 High, 8 Medium, 1 Low | 21, all Open; 20 High or Medium (95.2 percent) |
| Treatment plans | 9: 0 complete, 4 in progress, 5 planned (0 percent) | 10: 1 complete, 6 in progress, 3 planned (10 percent) | 21: 0 complete, 12 in progress, 9 planned (0 percent) |
| Cloud scenarios | 12: 3 Critical, 7 High, 2 Medium, 1 mitigated | 12: 4 Critical, 5 High, 3 Medium, 3 mitigated | 21, all High or Critical, 0 mitigated |

CloudPay’s highest risk was ransomware at 20 out of 25. The KRI dashboard showed two critical vulnerabilities unremediated beyond seven days. MediChart’s sharpest concern was cloud backup failure that would stop recovery of the electronic health record platform inside the required recovery time. That treatment was still Planned.

CloudPay business impact analysis in the report:

| Process | Criticality | RTO | RPO | MTPD |
| --- | --- | --- | --- | --- |
| Payment Processing | Critical | 1 hour | 1 hour | 4 hours |
| Merchant Portal and Customer Access | High | 4 hours | 2 hours | 12 hours |
| Corporate Communication and Collaboration | Medium | 4 hours | 4 hours | 20 hours |

Payment Processing depends on AWS, Stripe, the Cardholder Data Vault, and the Fraud Detection ML Pipeline. A populated register did not reduce exposure: completion stayed at 0 percent for CloudPay and the enterprise portfolio and at 10 percent for MediChart.

## Files

- [project-5-group-4-grc-virtual-lab.pdf](project-5-group-4-grc-virtual-lab.pdf) — Group 4 report, including the comparison tables and the CloudPay business impact analysis.
