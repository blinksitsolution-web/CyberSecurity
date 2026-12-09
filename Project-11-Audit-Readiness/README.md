# Audit readiness for a fictional company

Portfolio project 11. Original course label: none. This is a fictional training scenario written for the portfolio. SikaStack Ltd is not a client.

## Overview

James Ackah-Blay wrote a pre-audit pack for SikaStack Ltd, a company that exists only in this exercise. The pack is a gap assessment, an evidence request list, a test of design and a test of operating effectiveness, and a memo to the fictional directors. He is the author of the scenario. He is not engaged by the company.

Nothing in the pack was observed in a customer account. Technical gaps are the synthetic `gaps` profile from [Project 10](../Project-10-Compliance-as-Code/). Microsoft 365, Entra ID, and a live audit are out of scope.

## Objective

Show what a GRC specialist would put in front of a buyer who wants comfort on security and on Act 843 before any formal audit, and show the limit of evidence that came from a simulator.

## Approach

The company facts are written down as assumptions so the pack has a subject. The fifteen checks were rehearsed once, on 9 December 2026, against moto. The memo, the gap table, and the test plan all use that rehearsal and say it is not a customer result. Framework labels come from the [crosswalk](../Project-09-Control-Crosswalk/).

The memo is addressed to the fictional directors. “You” in that memo is the company. Where the memo refers to the author, it uses his name and then “he”.

## Key Findings

Assumptions stated in the gap assessment and the memo, not findings from a system:

- SikaStack Ltd is a fictional Accra company of about 18 staff. It sells invoicing software and processes customer contact details and invoice data.
- On the scenario it has not registered with the Data Protection Commission, it has no privacy notice, no retention schedule, no processor contract, and no breach or access procedure.
- It has no SOC 2 report and no ISO/IEC 27001 certificate. The memo says not to claim either.

The synthetic evidence file records 14 failures and 1 pass across the 15 checks. The pass is “no root access keys”, and it only means the simulator reported that field as zero. The failures named in the gap table are root MFA, password policy, console MFA for `finance-admin`, an access key older than 90 days, `AdministratorAccess` on a user, Block Public Access and default encryption for `sikastack-invoices`, EBS encryption by default, CloudTrail and log-file validation, SSH from `0.0.0.0/0`, and branch protection on `sikastack/billing`.

The evidence request list has seventeen items, E-01 to E-17. Every line is marked **not requested**. Nothing has been received.

The test plan has two parts. Part A is the Project 6 training audit. All six controls (M365-ITGC-01, M365-ITGC-02, M365-ITGC-03, ADV-ITGC-01, ADV-ITGC-02, ADV-ITAC-01) are marked not executed, because no population was obtained and the policies are still draft. Part B repeats the fifteen checks. Every SikaStack conclusion is “Not tested. No customer account.” One rehearsal is not a period.

Section notes carried into the memo from the crosswalk: section 31, as read, does not set 72 hours; section 35(10), as read, states forty days and still needs a Gazette check; section 58 says a controller may appoint a data protection supervisor.

## Recommendations

The memo’s list, if the scenario were the true position of a real account:

- Do not claim a certification the company does not have. Offer the controls that actually operate, the known gaps, and a date.
- Register before describing the company as compliant with Act 843, and confirm sections 27, 46, 50, 53, and 55 against the Gazette.
- Turn on root MFA, set the password-policy baseline or document a different one, require MFA for console users, retire keys older than 90 days, remove direct `AdministratorAccess`, block public S3 access, encrypt buckets and EBS by default, create a multi-region CloudTrail with log-file validation, remove SSH from the whole internet, and protect `main` on `sikastack/billing`.
- Write a breach procedure and an access procedure. Do not copy a 72-hour figure from the GDPR into the procedure and call it Act 843.
- Send a buyer the registration status, the privacy notice, the processor list, and a one-page table of control, evidence, and gap. Where the evidence is a configuration export, include the time and a SHA-256 hash. Do not send a screenshot and call it operating effectiveness for a year.

He can rehearse the checks again against a synthetic account. He cannot connect them to a real account from this portfolio, and he has not done so.

## Files

- [gap-assessment.md](gap-assessment.md) — 22 rows: registration and privacy duties, the fifteen synthetic check results, and the buyer’s question about a SOC 2 or ISO certificate.
- [evidence-request-list.md](evidence-request-list.md) — seventeen requests, each marked not requested, with the role that would own it.
- [tod-toe-test-plan.md](tod-toe-test-plan.md) — design and operating-effectiveness procedures for the six Project 6 controls and the fifteen checks. Conclusions are blank or “not tested”.
- [advisory-memo.md](advisory-memo.md) — the note to the fictional directors: what not to claim, what to close, and what to send a buyer.

## Skills Demonstrated

Separating an assumption from an observation, asking for evidence that would show a control across a period, and writing the advice a buyer would receive without turning a simulator result into an audit opinion.
