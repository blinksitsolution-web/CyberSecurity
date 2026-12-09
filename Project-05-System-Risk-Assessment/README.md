# IT system risk assessment

Portfolio project 05. Original course label: YesYouCan CyberSecure Project 4 (individual), November 2026.

## Overview

I prepared a 58-page initial Tier 3 risk assessment, dated 2 November 2026, of two systems at Trinity Valley Health Partners (TVHP). TVHP in this assessment is a fictional regional healthcare provider in Dallas, Texas, and a HIPAA covered entity. I am the only assessor named in the team table. Risk-owner names in the register are roles in that assumed organisation, not named people.

I carried this out as a desk assessment. I combined vendor and government sources with an assumed configuration. I performed no technical testing. Controls I marked assumed have to be verified before anyone accepts the residual ratings. The next review date on the cover is February 2027.

## Objective

Set a baseline risk profile for each system after vendor support ended, rate threat events on a 5 by 5 scale, map each score to a NIST SP 800-30 qualitative level (Table I-2), and recommend treatments with owners, dates, and a target residual profile.

## Approach

Risk score is likelihood times impact, each from 1 to 5, over a 12-month horizon. Lab bands are Critical 20–25, High 12–19, Medium 6–11, and Low 1–5. I also mapped each score to the NIST SP 800-30 level and reported both. Prioritisation uses the lab score. Threat sources and events come from NIST SP 800-30 Tables D-2, E-2, and E-3. Treatment rows also carry NIST SP 800-53 control identifiers. I evaluated the assumed controls against HIPAA, and for the firewall against CIS Controls v8, NIST CSF 2.0, and the PCI DSS v4.0.1 rule-review requirement. All twenty risks were Open on 2 November 2026.

I entered the same twenty risks, plus controls, in the GRC Practice Lab. Appendix IV is where I kept the lab screenshots.

## Key Findings

**Part A — Microsoft Exchange Server 2019 (EXCH01/EXCH02).** On-premises Exchange Server 2019 CU15, two-node database availability group in the Dallas data centre, about 1,400 mailboxes containing ePHI, publishing OWA, ECP, EWS, ActiveSync, MAPI/HTTP, and Autodiscover on TCP 443. Extended support ended on 14 October 2025 and the paid Extended Security Update programme ended on 31 October 2026.

I identified ten risks, all High or above at inherent level: 2 Critical and 8 High on the lab scale; 2 Very High, 5 High, and 3 Moderate on the NIST scale. Overall inherent risk is Critical (NIST: Very High). Highest items:

- EX-01, score 20, Critical: unsupported Exchange 2019 with no patches after the ESU end, owned at risk level by the CIO.
- EX-02, score 20, Critical: Exchange web-endpoint flaws (ProxyLogon, ProxyShell, ProxyNotShell), which I cited from the CISA Known Exploited Vulnerabilities catalog.
- EX-05, score 16, High: password-only OWA and ActiveSync logon.

If the recommended controls are in place, the target residual is 7 Medium and 3 Low, with no High or Critical remaining. Interim hardening cannot remove the lifecycle exposure. Only migration, which I treated as Avoid under EX-01, does that. The migration target is Exchange Server Subscription Edition or Exchange Online by 31 March 2027.

**Part B — Cisco ASA 5516-X and Secure Client remote-access VPN (DAL-FW01/02).** An active/standby pair running ASA Software 9.16.x, for about 600 remote staff and two third-party support vendors. Hardware Last Date of Support was 31 August 2026, so the platform cannot run ASA 9.17 or later.

I identified ten risks: 3 Critical, 5 High, and 2 Medium on the lab scale; 3 Very High, 4 High, 2 Moderate, and 1 Low on the NIST scale. Overall inherent risk is Critical (NIST: Very High). Highest items:

- ASA-03, score 25, Critical: password-only VPN logins (CVE-2023-20269). I cited CISA advisory AA24-109A. That advisory names this weakness as the entry Akira and LockBit affiliates have used.
- ASA-01, score 20, Critical: end-of-support ASA 5516-X.
- ASA-02, score 20, Critical: VPN web-server flaws CVE-2025-20333 and CVE-2025-20362, which I cited with CISA Emergency Directive 25-03.

The target residual is 6 Medium and 4 Low.

**What the lab showed.** The risk-matrix summary shows 20 risks, 5 Critical and 13 High. I had recorded no treatments in the lab (0 of 20 treated), so the lab residual heatmap equals the inherent heatmap. The control library shows 11 controls, 4 Partially Effective and 7 Ineffective. The residual figures in the written register are the planned result of treatment, not a measured result. The lab screenshot is the untreated position.

Headcount and the configuration are scenario assumptions. I marked them that way.

## Recommendations

- Exchange: migrate by 31 March 2027. Until then, take ECP and PowerShell off the internet behind a pre-authenticating proxy, enforce MFA, enable Extended Protection, centralise Exchange logs, and make backups immutable.
- ASA: verify the ASA build and complete the Emergency Directive 25-03 hunt by 15 November 2026, enforce MFA on every VPN profile by 30 November 2026, remove management access from the outside interface by 15 December 2026, and replace the hardware by 31 March 2027.
- Refresh the assessment at least quarterly while Exchange 2019 remains in service, when a new Exchange vulnerability is added to the CISA KEV catalog, and when the migration completes.
- Verify every control I marked assumed before accepting a residual rating. The lab still shows 0 of 20 risks treated.

## Challenges and Limitations

I did not test EXCH01 or DAL-FW01. Every existing control I marked assumed is still an assumption. The target residuals are what the scores become if the treatments land, not what I measured. The lab heatmap makes that limit obvious: 0 of 20 treated, so residual equals inherent.

## Lessons Learned

This exercise helped me understand why a planned residual and a lab heatmap must not be written as the same fact. I can recommend migration by 31 March 2027. I cannot say the risk has already fallen.

Keeping the lab score and the NIST qualitative level side by side also stopped me from calling a 12 both High and Moderate without saying which scale I meant.

## Skills Demonstrated

A NIST SP 800-30 Tier 3 desk assessment, a 5 by 5 score kept separate from the NIST qualitative level, treatment dates with a stated residual, and a clear line between a planned residual and a lab heatmap that still shows no treatments.

## Project Files

[![Exchange and Cisco ASA risk assessment – page 1 preview](assets/project-4-exchange-and-cisco-asa-risk-assessment-preview.png)](project-4-exchange-and-cisco-asa-risk-assessment.pdf)

[📄 View the full PDF](project-4-exchange-and-cisco-asa-risk-assessment.pdf) — my 58-page assessment of Exchange 2019 and the ASA 5516-X, including both executive summaries, the twenty risk statements, and the GRC Practice Lab screenshots in Appendix IV.
