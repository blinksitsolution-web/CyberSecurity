# IT system risk assessment

Portfolio project 05. Course title: YesYouCan CyberSecure Project 4 (individual). Assessment date in the report: 2 November 2026. Next review on the cover: February 2027.

## Problem

Set a baseline risk profile for two end-of-support systems, rate threat events, and recommend treatments with owners, dates, and a target residual profile.

## Scope

A 58-page desk assessment of Trinity Valley Health Partners (TVHP). TVHP in this assessment is a fictional regional healthcare provider in Dallas, Texas, and a HIPAA covered entity. I am the only assessor named. Risk-owner names are roles in that assumed organisation, not named people.

Where the report says “production IT systems”, that is the fictional scenario. I performed no technical testing. Controls marked assumed have to be verified before anyone accepts the residual ratings. Headcount and the configuration are scenario assumptions.

## Method

Risk score is likelihood times impact, each from 1 to 5, over a 12-month horizon. Lab bands are Critical 20–25, High 12–19, Medium 6–11, and Low 1–5. Each score is also mapped to the NIST SP 800-30 qualitative level. Prioritisation uses the lab score. I entered the same twenty risks in the GRC Practice Lab. Appendix IV holds the lab screenshots. All twenty risks were Open on 2 November 2026.

## Frameworks

NIST SP 800-30 Rev. 1 (Tier 3). Treatment rows carry NIST SP 800-53 control identifiers. The assumed controls are discussed against HIPAA, and for the firewall against CIS Controls v8, NIST CSF 2.0, and the PCI DSS v4.0.1 rule-review requirement.

## Key findings

**Microsoft Exchange Server 2019 (EXCH01/EXCH02).** Exchange Server 2019 CU15, two-node database availability group, about 1,400 mailboxes containing ePHI. Extended support ended on 14 October 2025. The paid Extended Security Update programme ended on 31 October 2026.

Ten risks, all High or above at inherent level: 2 Critical and 8 High on the lab scale; 2 Very High, 5 High, and 3 Moderate on the NIST scale. Overall inherent risk is Critical (NIST: Very High).

- EX-01, score 20, Critical: unsupported Exchange 2019 with no patches after the ESU end.
- EX-02, score 20, Critical: Exchange web-endpoint flaws (ProxyLogon, ProxyShell, ProxyNotShell), cited from the CISA Known Exploited Vulnerabilities catalog.
- EX-05, score 16, High: password-only OWA and ActiveSync logon.

If the recommended controls are in place, the target residual is 7 Medium and 3 Low. The report treats migration (Avoid under EX-01) as the only treatment that removes the lifecycle exposure. The migration target is Exchange Server Subscription Edition or Exchange Online by 31 March 2027.

**Cisco ASA 5516-X and Secure Client remote-access VPN (DAL-FW01/02).** An active/standby pair running ASA Software 9.16.x, for about 600 remote staff and two third-party support vendors. Hardware Last Date of Support was 31 August 2026.

Ten risks: 3 Critical, 5 High, and 2 Medium on the lab scale; 3 Very High, 4 High, 2 Moderate, and 1 Low on the NIST scale. Overall inherent risk is Critical (NIST: Very High).

- ASA-03, score 25, Critical: password-only VPN logins (CVE-2023-20269), cited with CISA advisory AA24-109A.
- ASA-01, score 20, Critical: end-of-support ASA 5516-X.
- ASA-02, score 20, Critical: VPN web-server flaws CVE-2025-20333 and CVE-2025-20362, cited with CISA Emergency Directive 25-03.

The target residual is 6 Medium and 4 Low.

**What the lab showed.** The risk-matrix summary shows 20 risks, 5 Critical and 13 High. No treatments were recorded in the lab (0/20 treated), so the lab residual heatmap equals the inherent heatmap. The control library shows 11 controls, 4 Partially Effective and 7 Ineffective, with a twelfth control still pending entry. The residual figures in the written register are the planned result of treatment, not a measured result.

## Files

- [project-4-exchange-and-cisco-asa-risk-assessment.pdf](project-4-exchange-and-cisco-asa-risk-assessment.pdf) — the assessment, including both executive summaries, the twenty risk statements, and the GRC Practice Lab screenshots in Appendix IV.
