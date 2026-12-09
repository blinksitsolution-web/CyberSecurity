# CIS benchmark risk register (Group 4)

Portfolio project 03. Original course label: Maxim Nyansa Week 3, security controls and CIS benchmarks, 19–23 October 2026.

## Overview

Our group turned the top 20 failed recommendations from a CIS-CAT Pro Assessor run into a risk register for one Windows 11 host. I am a member of Group 4. The Assessor column says Group 4 on every row. The workbook does not say which rows I wrote, so I do not assign any row to myself.

We took the source as CIS-CAT Pro Assessor v4.67.0, host MaximSvr001, CIS Microsoft Windows 11 Enterprise Benchmark v5.1.0, profile Level 1 plus BitLocker, run Wednesday 21 October 2026 at 12:36:58. The score we recorded is 84/416 (20 percent): 84 pass, 332 fail, and 2 manual. This workbook is the top 20 only. It is not the full set of 416 recommendations, and we did not put the HTML assessment evidence in the folder.

## Objective

Turn the highest-priority failed benchmark items into a risk register with likelihood, impact, a score, a current-control statement, a recommendation, a priority, and a CIS Controls v8 label.

## Approach

We scored overall exposure as likelihood times impact, each from 1 to 5. On the Scale sheet the bands and treatment windows are Critical 20–25 within 7 days, High 10–16 within 30 days, Medium 5–9 within 90 days, and Low 1–4 in the next baseline cycle or by formal acceptance. Those windows sit on the scale. The register rows do not carry a due date.

Configured values sit in the collapsed Assessment Evidence of the HTML report and are not printed in the export, so we recorded Actual as FAIL (not at the recommended state). The scale also refers to Core and Adjacent ownership sheets. Those sheets are not in this workbook. We kept two sheets: Risk Register - Top 20, and Scale & Legend.

## Key Findings

All 20 rows are FAIL. Eleven score 20 (Critical, likelihood 4, impact 5). Eight score 16 (High, likelihood 4, impact 4). One scores 15 (High, likelihood 3, impact 5). No row is below High.

The eleven Critical items, all priority TOP 5:

- Firewall state On for Domain, Private, and Public (CIS 9.1.1, 9.2.1, 9.3.1), and inbound connections set to Block for the same three profiles (CIS 9.1.2, 9.2.2, 9.3.2). Priority TOP 5 #1. Windows Defender Firewall profile settings are not enforced by Group Policy.
- Credential Guard enabled with UEFI lock (CIS 18.9.5.5), WDigest Authentication disabled (CIS 18.4.7), Virtualization Based Security enabled (CIS 18.9.5.1), and LSASS as a protected process with UEFI lock (CIS 18.9.27.2). Priority TOP 5 #2.
- UAC restrictions on local accounts for network logons enabled (CIS 18.4.1). Priority TOP 5 #3.

High items:

- Admin Approval Mode for the built-in Administrator (CIS 2.3.17.1) and the elevation prompt for administrators (CIS 2.3.17.2), both score 16, TOP 5 #3 supporting.
- Deny write access to removable drives not protected by BitLocker (CIS 18.10.10.3.14), AutoRun default behaviour (CIS 18.10.8.2), and AutoPlay off for all drives (CIS 18.10.8.3), all score 16, TOP 5 #4.
- BitLocker operating-system drive recovery method (CIS 18.10.10.2.3), score 15, TOP 5 #5. No BitLocker Group Policy is defined for this drive type.
- Machine inactivity limit of 900 seconds or fewer and not zero (CIS 2.3.7.3), Mark of the Web on files copied from insecure sources (CIS 18.10.29.2), and SmartScreen set to warn and prevent bypass (CIS 18.10.77.2.1), all score 16 and marked HIGH, next priority.

The host line records no IP address.

## Recommendations

Each row carries the CIS recommended value and the Group Policy path. On our scale, Critical items are remediated within 7 days with board-level visibility, and High items within 30 days. We have not recorded that any of those changes were applied.

## Challenges and Limitations

We could score what CIS-CAT marked FAIL. We could not read the configured value, because that sits in the HTML evidence we did not file. Actual is therefore FAIL, not a quoted setting. The top 20 is not the other 396 recommendations, and the score of 84/416 belongs to the full run, not to these 20 rows alone.

## Lessons Learned

This exercise helped our group see that a benchmark fail is not yet a risk statement. Likelihood, impact, and a treatment window turn the fail into something a manager can schedule. Leaving the Assessor column as Group 4 is the honest record when the sheet does not split the work.

## Skills Demonstrated

Reading a CIS-CAT score, scoring failed benchmark items as likelihood times impact, grouping them into treatment priorities, and leaving the assessor as the group when the file does not split the work.

## Project Files

- [group-4-cis-cat-top-20-risk-register.xlsx](group-4-cis-cat-top-20-risk-register.xlsx) — our top 20 failed recommendations for MaximSvr001, plus the likelihood, impact, and treatment scale. The CIS-CAT HTML or full export is not in this folder.
