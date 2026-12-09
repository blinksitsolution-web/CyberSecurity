# Group 4 — CIS benchmark, top 20 risks

Portfolio project 03. Original course label: Maxim Nyansa Week 3, computer systems and secure workstations, 19–23 October 2026, Group 4 CIS-CAT top 20. There is no separate individual Week 3 write-up in this repository.

| | |
| --- | --- |
| Context | A CIS-CAT assessment of one Windows 11 workstation, turned into a risk register. The spreadsheet's own note is the source of the score and the date. |
| Scope | Host `MaximSvr001`, Microsoft Windows 11 Enterprise, CIS Microsoft Windows 11 Enterprise Benchmark v5.1.0, Level 1 plus BitLocker. The sheet says the IP address was not recorded. This folder holds the top 20 rows, not the full finding list. |
| Method | Likelihood times impact, with the scale on the second sheet. The note says configured values were not printed in the PDF export, so "Actual" is recorded as fail rather than as a measured setting. |
| Frameworks | CIS Benchmark and CIS Controls v8, as cited on the sheet. This is not an ISO/IEC 27001 or SOC 2 assessment. |
| Deliverables | [group-4-cis-cat-top-20-risk-register.xlsx](group-4-cis-cat-top-20-risk-register.xlsx) |
| Role | Group 4. The assessor column says "Group 4". The sheet does not divide the work by person, so this page does not assign rows to James Ackah-Blay alone. |
| Outcome | A prioritised register of failed recommendations, with a GPO path for each. The source note records the scan score as 84 passed out of 416 (84 pass, 332 fail, 2 manual) on Wednesday 21 October 2026 at 12:36:58, CIS-CAT Pro Assessor v4.67.0. A 172-row register is not in this repository. |

`MaximSvr001` is a training-lab host name from the group's sheet. It is not a customer system. The workbook includes threat descriptions used to score the rows. This page lists the recommendations and the scores only.

This is not YesYouCan Project 4. Project 4, dated November 2026, is James Ackah-Blay's individual assessment of Exchange Server 2019 and a Cisco ASA 5516-X for the fictional Trinity Valley Health Partners.

## Top 20, as entered by the group

| Priority | Score | Recommendation, first line of the vulnerability cell | Theme |
| --- | --- | --- | --- |
| Top 5, item 1 | 20 Critical | CIS 9.1.1 firewall state, domain profile, On | Host firewall |
| Top 5, item 1 | 20 Critical | CIS 9.2.1 firewall state, private profile, On | Host firewall |
| Top 5, item 1 | 20 Critical | CIS 9.3.1 firewall state, public profile, On | Host firewall |
| Top 5, item 1, supporting | 20 Critical | CIS 9.1.2 inbound connections, domain, Block | Host firewall |
| Top 5, item 1, supporting | 20 Critical | CIS 9.2.2 inbound connections, private, Block | Host firewall |
| Top 5, item 1, supporting | 20 Critical | CIS 9.3.2 inbound connections, public, Block | Host firewall |
| Top 5, item 2 | 20 Critical | CIS 18.9.5.5 Credential Guard, Enabled with UEFI lock | Credential protection |
| Top 5, item 2, supporting | 20 Critical | CIS 18.4.7 WDigest Authentication, Disabled | Credential protection |
| Top 5, item 2, supporting | 20 Critical | CIS 18.9.5.1 Virtualization Based Security, Enabled | Credential protection |
| Top 5, item 2, supporting | 20 Critical | CIS 18.9.27.2 LSASS as a protected process, Enabled with UEFI lock | Credential protection |
| Top 5, item 3 | 20 Critical | CIS 18.4.1 UAC restrictions on local accounts for network logons, Enabled | Privilege elevation |
| Top 5, item 3, supporting | 16 High | CIS 2.3.17.1 Admin Approval Mode for the built-in Administrator, Enabled | Privilege elevation |
| Top 5, item 3, supporting | 16 High | CIS 2.3.17.2 elevation prompt for administrators, secure desktop | Privilege elevation |
| Top 5, item 4 | 16 High | CIS 18.10.10.3.14 deny write to removable drives not protected by BitLocker | BitLocker |
| Top 5, item 4, supporting | 16 High | CIS 18.10.8.2 AutoRun, do not execute autorun commands | Removable media |
| Top 5, item 4, supporting | 16 High | CIS 18.10.8.3 turn off Autoplay, all drives | Removable media |
| Top 5, item 5 | 15 High | CIS 18.10.10.2.3 BitLocker operating-system drive recovery, Enabled | BitLocker |
| Next | 16 High | CIS 2.3.7.3 machine inactivity limit, 900 seconds or fewer, not zero | Session lock |
| Next | 16 High | CIS 18.10.29.2 do not strip the Mark of the Web, Disabled | Exploit mitigation |
| Next | 16 High | CIS 18.10.77.2.1 SmartScreen, warn and prevent bypass | Malware and phishing |

The second sheet defines the scale the group used: likelihood and impact from 1 to 5, score = likelihood × impact, critical 20–25, high 10–16, medium 5–9, low 1–4.
