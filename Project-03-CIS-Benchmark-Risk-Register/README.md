# CIS Benchmark Risk Register – Windows 11 Security Assessment

Portfolio project 03. Original course label: Maxim Nyansa Week 3, security controls and CIS benchmarks, 19–23 October 2026. Group 4 is the team context for that course assessment.

## 1. Project Overview

I led a Windows 11 security assessment for one host, MaximSvr001, and turned the highest-priority CIS benchmark failures into a risk register. This page is my individual portfolio record of that work.

The source I reviewed is CIS-CAT Pro Assessor v4.67.0, host MaximSvr001, CIS Microsoft Windows 11 Enterprise Benchmark v5.1.0, profile Level 1 + BitLocker, run Wednesday 21 October 2026 at 12:36:58. The score is 84/416 (20 percent): 84 passed, 332 failed, and 2 manual. The 84 passed results and the 332 failed results are the 416 scored items. The 2 manual results sit outside that total. The workbook covers the top 20 failed recommendations only. It is not the full set of 416 recommendations, and the HTML assessment evidence is not in this folder.

## 2. My Role and Responsibilities

I led the project. I reviewed the CIS-CAT Pro Assessor results, and I developed and structured the risk register. I applied a risk-scoring methodology based on likelihood multiplied by impact, each on a five-point scale.

As Team Lead, I coordinated the project activities and ensured the deliverable was properly structured. As Team Lead, I maintained the original Group 4 identification in the assessment workbook while documenting this project in my individual portfolio. The Assessor column says Group 4 on every row.

## 3. Project Objectives

Turn the highest-priority failed benchmark items into a risk register with likelihood, impact, a score, a current-control statement, a recommendation, a priority, a category, and a CIS Controls v8 label.

## 4. Tools and Technologies

- CIS-CAT Pro Assessor v4.67.0, the report I reviewed for MaximSvr001.
- CIS Microsoft Windows 11 Enterprise Benchmark v5.1.0, profile Level 1 + BitLocker.
- The assessment workbook, with two sheets: Risk Register - Top 20, and Scale & Legend.

## 5. Assessment Methodology

Reviewing the assessor output meant reading a FAIL against the recommended value, not against a quoted configured setting. Configured values sit in the collapsed Assessment Evidence of the HTML report and are not printed in the export, so Actual is recorded as FAIL (not at the recommended state).

The scale sheet refers to Core and Adjacent ownership sheets. Those sheets are not in this workbook. I kept the two sheets that are.

## 6. Risk Scoring and Prioritisation

Likelihood and impact each run from 1 to 5. Overall exposure is the product of the two. On the Scale sheet the bands and treatment windows are:

| Score | Band | Treatment window |
| --- | --- | --- |
| 20–25 | Critical | Remediate within 7 days; board-level visibility |
| 10–16 | High | Remediate within 30 days |
| 5–9 | Medium | Remediate within 90 days via baseline GPO |
| 1–4 | Low | Remediate in the next baseline cycle, or formally accept |

Those windows sit on the scale. The register rows do not carry a due date. Priorities on the rows run from TOP 5 #1 through TOP 5 #5, with supporting rows marked as such, and three further rows marked HIGH - next priority.

## 7. Key Findings

All 20 rows are FAIL. Eleven score 20 (Critical, likelihood 4, impact 5). Eight score 16 (High, likelihood 4, impact 4). One scores 15 (High, likelihood 3, impact 5). No row is below High.

The host line records no IP address. The score of 84/416 belongs to the full run, not to these 20 rows alone.

CIS Controls v8 labels come from the report column. Three privilege-elevation rows, CIS 18.4.1, 2.3.17.1, and 2.3.17.2, are marked Not Explicitly Mapped. The other seventeen rows carry a v8 control name.

## 8. Critical Risk Findings

Eleven rows score 20. The treatment window on the scale for a Critical score is 7 days. None of these changes is recorded as applied.

| CIS ID | Risk | Score | Priority | Category | Treatment window |
| --- | --- | --- | --- | --- | --- |
| 9.1.1 | Windows Firewall: Domain: Firewall state set to On (recommended) | 20 (4×5) | TOP 5 - #1 | Host-based firewall (CIS Safeguard 4.4/4.5) | 7 days |
| 9.2.1 | Windows Firewall: Private: Firewall state set to On (recommended) | 20 (4×5) | TOP 5 - #1 | Host-based firewall (CIS Safeguard 4.4/4.5) | 7 days |
| 9.3.1 | Windows Firewall: Public: Firewall state set to On (recommended) | 20 (4×5) | TOP 5 - #1 | Host-based firewall (CIS Safeguard 4.4/4.5) | 7 days |
| 9.1.2 | Windows Firewall: Domain: Inbound connections set to Block (default) | 20 (4×5) | TOP 5 - #1 (supporting) | Host-based firewall (CIS Safeguard 4.4/4.5) | 7 days |
| 9.2.2 | Windows Firewall: Private: Inbound connections set to Block (default) | 20 (4×5) | TOP 5 - #1 (supporting) | Host-based firewall (CIS Safeguard 4.4/4.5) | 7 days |
| 9.3.2 | Windows Firewall: Public: Inbound connections set to Block (default) | 20 (4×5) | TOP 5 - #1 (supporting) | Host-based firewall (CIS Safeguard 4.4/4.5) | 7 days |
| 18.9.5.5 | Credential Guard enabled with UEFI lock | 20 (4×5) | TOP 5 - #2 | Credential & kernel integrity protection (VBS / Credential Guard / LSA / WDigest / ELAM) | 7 days |
| 18.4.7 | WDigest Authentication disabled | 20 (4×5) | TOP 5 - #2 (supporting) | Credential & kernel integrity protection (VBS / Credential Guard / LSA / WDigest / ELAM) | 7 days |
| 18.9.5.1 | Virtualization Based Security enabled | 20 (4×5) | TOP 5 - #2 (supporting) | Credential & kernel integrity protection (VBS / Credential Guard / LSA / WDigest / ELAM) | 7 days |
| 18.9.27.2 | LSASS configured to run as a protected process, enabled with UEFI lock | 20 (4×5) | TOP 5 - #2 (supporting) | Credential & kernel integrity protection (VBS / Credential Guard / LSA / WDigest / ELAM) | 7 days |
| 18.4.1 | UAC restrictions applied to local accounts on network logons | 20 (4×5) | TOP 5 - #3 | Privilege elevation control (UAC / installer elevation) | 7 days |

The firewall current-control note is the same on those six rows: Windows Defender Firewall profile settings are not enforced by Group Policy.

## 9. High Risk Findings

Nine rows are High. Eight score 16. One, the BitLocker operating-system drive recovery method, scores 15. The treatment window on the scale for a High score is 30 days. None of these changes is recorded as applied.

| CIS ID | Risk | Score | Priority | Category | Treatment window |
| --- | --- | --- | --- | --- | --- |
| 2.3.17.1 | Admin Approval Mode for the built-in Administrator account enabled | 16 (4×4) | TOP 5 - #3 (supporting) | Privilege elevation control (UAC / installer elevation) | 30 days |
| 2.3.17.2 | Elevation prompt for administrators set to prompt for consent on the secure desktop, or higher | 16 (4×4) | TOP 5 - #3 (supporting) | Privilege elevation control (UAC / installer elevation) | 30 days |
| 18.10.10.3.14 | Deny write access to removable drives not protected by BitLocker | 16 (4×4) | TOP 5 - #4 | Data-at-rest encryption - BitLocker | 30 days |
| 18.10.8.2 | AutoRun default behaviour set to do not execute any autorun commands | 16 (4×4) | TOP 5 - #4 (supporting) | Removable media, peripherals & DMA | 30 days |
| 18.10.8.3 | AutoPlay turned off for all drives | 16 (4×4) | TOP 5 - #4 (supporting) | Removable media, peripherals & DMA | 30 days |
| 18.10.10.2.3 | BitLocker-protected operating system drives: recovery method enabled | 15 (3×5) | TOP 5 - #5 | Data-at-rest encryption - BitLocker | 30 days |
| 2.3.7.3 | Machine inactivity limit of 900 seconds or fewer, and not zero | 16 (4×4) | HIGH - next priority | Session lock & physical-access protection | 30 days |
| 18.10.29.2 | Mark of the Web still applied to files copied from insecure sources (the setting that would suppress it is Disabled) | 16 (4×4) | HIGH - next priority | Exploit mitigation & OS hardening | 30 days |
| 18.10.77.2.1 | Windows Defender SmartScreen set to warn and prevent bypass | 16 (4×4) | HIGH - next priority | Malware, phishing & untrusted-app defence | 30 days |

The BitLocker recovery row notes that no BitLocker Group Policy is defined for this drive type, that all 39 BitLocker recommendations failed, and that the export does not show whether any volume is actually encrypted.

## 10. Recommended Remediation

Each row carries the CIS recommended value and the Group Policy path. Critical items are to be remediated within 7 days, with board-level visibility, and High items within 30 days. I have not recorded that any of those changes were applied.

The firewall rows point at a dedicated workstation-firewall GPO and a check with `Get-NetFirewallProfile`. The BitLocker recovery row points at the operating-system drive recovery policy, then `manage-bde -status`, and recovery passwords in AD DS or Entra ID. Those steps are recommendations in the workbook. They are not a record of work completed on MaximSvr001.

## 11. Challenges and Limitations

Scoring was possible for what CIS-CAT marked FAIL. The configured value was not available, because it sits in the HTML evidence that is not in this folder. Actual is therefore FAIL, not a quoted setting. The top 20 is not the other failed recommendations, and the score of 84/416 belongs to the full run, not to these 20 rows alone. The scale mentions Core and Adjacent sheets that are not in the workbook.

## 12. Lessons Learned

Translating a CIS failure into an actionable risk meant writing the asset, the missing setting, the threat, and the loss on the same row. A FAIL by itself does not tell a manager what to schedule.

Likelihood and impact, each on a five-point scale, kept a severe but less likely item distinct from a severe and likely one. That is why the BitLocker recovery row scores 15 (3×5) and stays High, while the firewall rows score 20 (4×5) and sit at Critical.

Prioritisation then put a treatment window on the band: 7 days for Critical and 30 days for High. The TOP 5 labels and the three HIGH - next priority rows are how I ordered work inside those windows.

Mapping to CIS Controls v8 was a column I took from the report, not a second assessment. Where the report says Not Explicitly Mapped, I left that label in place rather than inventing a control number.

Using CIS benchmarks to evaluate Windows configuration showed a repeatable way to compare one host with a published Level 1 + BitLocker profile. The benchmark states the recommended value. It does not, in this export, show the value that was configured.

Evidence collection and validation stopped at the assessor summary and the top-20 register. Without the HTML evidence I cannot confirm the configured value, and I do not treat FAIL as a quoted setting.

Leading and documenting a practical GRC exercise meant keeping the register structured, the scale explicit, and the Group 4 identification on the workbook while writing this portfolio page as my own record.

## 13. Skills Demonstrated

Leading the assessment, reviewing a CIS-CAT score, structuring a register, scoring failed benchmark items as likelihood times impact, prioritising treatment windows, recording CIS Controls v8 labels from the report, and documenting what the evidence does not show.

## 14. Project Files

- [group-4-cis-cat-top-20-risk-register.xlsx](group-4-cis-cat-top-20-risk-register.xlsx) — the top 20 failed recommendations for MaximSvr001, plus the likelihood, impact, and treatment scale. The Assessor column is Group 4. The CIS-CAT HTML or full export is not in this folder.
