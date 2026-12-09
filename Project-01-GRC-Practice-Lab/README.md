# GRC practice lab: control register, mapping, and lifecycle

Portfolio project 01. Original course label: Maxim Nyansa Week 1, GRC fundamentals, 5–9 October 2026.

## Overview

I used the GRC Practice Lab on 8 October 2026 to see how one register holds risks, controls, treatments, and a control lifecycle. I worked from the dashboard and the lifecycle view, and I wrote down the counts, the six controls on screen, their maturity scores, and the review dates. This was an individual lab. It was not an assessment of a named organisation.

## Lab Objectives

I set out to do four things:

- Read the dashboard counts for risks, controls, treatments, and lifecycle records.
- Follow a control from proposal through retirement.
- Keep a control's stage separate from its maturity score.
- See why a control register is mapped to a framework, using NIST Cybersecurity Framework 2.0 as the example.

## Tools and Environment

The lab environment was the GRC Practice Lab. The dashboard brings together the risk register, the control register, treatment records, and a six-stage lifecycle. NIST CSF 2.0 is the framework I used as the mapping example. It is a way to understand, assess, prioritise, and communicate cybersecurity risk. I did not finish a mapping in this exercise.

## My Approach

I opened the dashboard and recorded the four counts. I then opened the lifecycle view. Six controls were on screen, one in each stage, with an owner, a review date, and a maturity score where the screen showed one. I averaged those six scores from the values on screen. I compared the review dates with 8 October 2026. I did not test the controls, and I did not open a separate control-register view that would show framework mappings.

## Dashboard Observations

| Dashboard metric | Count I observed | What that count tells me |
| --- | ---: | --- |
| Risk Register | 12 | Twelve risk records were on the dashboard. |
| Controls | 35 | The control-register count was 35. |
| Treatments | 4 | Four risk-treatment records were indicated. |
| Control Lifecycle | 6 | Six lifecycle records, one control in each stage. |

These counts show how the platform organises the register. They do not show that every risk has a fitting control, or that a treatment has reduced the risk.

## Control Lifecycle Analysis

| Stage | Control | Maturity |
| --- | --- | --- |
| Proposed | Encrypted Backups with Quarterly Restore Testing | 1/5 |
| Designed | Review User Access Rights and Enforce Least-Privilege Permissions | 2/5 |
| Implemented | Security Awareness Training and Phishing Simulations | 2/5 |
| Operating | Multi-Factor Authentication for Privileged and Customer-Facing Access | 1/5 |
| Monitoring | Centralized SIEM with 24/7 Monitoring and Alerting | 1/5 |
| Retired | Legacy FTP File Transfer Restriction | 3/5 |

Three scores are 1/5, two are 2/5, and one is 3/5. The average of these six scores is 1.67 out of 5. That average is low. It is not, by itself, proof that a control is ineffective. I would need the scoring criteria and the evidence behind each score before I treated a 1/5 as a failed control.

Stage and maturity answer different questions. Operating means the control is in use. A maturity of 1/5 on that same control means the recorded maturity is still low: testing, documentation, or effectiveness may still be thin. Multi-factor authentication is the clear case. It sits at Operating and scores 1/5.

| Control | Review date | Position on 8 October 2026 |
| --- | --- | --- |
| Encrypted backups (Proposed) | 1 September 2026 | Overdue. The date had already passed. |
| User-access review (Designed) | 30 October 2026 | Still ahead. |
| Centralized SIEM (Monitoring) | 30 October 2026 | Still ahead. |
| Multi-factor authentication (Operating) | 15 November 2026 | Still ahead. |
| Security awareness training (Implemented) | 1 December 2026 | Still ahead. |

The dashboard also showed design and go-live dates for several controls. I used those only as milestone markers.

The six rows are one example of each stage. I do not treat them as the full set of 35 controls.

## Key Findings and Analysis

The useful GRC question is not how large the register is. It is whether each control has a stage, an owner, a review date, and a maturity score that someone can challenge.

One control in each stage is a teaching layout. It shows the path from proposal to retirement. It is not a picture of how a live register is distributed.

NIST CSF 2.0 is the kind of map this register needs. A control such as backup testing or multi-factor authentication should point at a function and a category, so the register uses the same language as the risk discussion. That mapping is still to do. I have not done it here.

The overdue backup review is the item I would act on first. A Proposed control whose review date is already past is a record that nobody has picked up.

## Challenges and Limitations

I could check the dashboard counts, the six lifecycle rows, the maturity scores, and the review dates, because those were on the screenshot I used.

I could not verify ten new controls, and I could not verify a mapping of each control to at least two frameworks. That needs a separate control-register screenshot. I do not have it, so I do not claim those additions or those mappings.

The other 29 controls, if the count of 35 is right, are a number. I did not review them one by one.

## Recommendations

These are actions I would take from what I saw. They are not extra observations.

- Update the encrypted-backup record. Its review date of 1 September 2026 was already past on 8 October 2026.
- Keep a stage, an owner, and a next review date on every control, and read the maturity score separately from the stage.
- Do not use the four dashboard counts as evidence that risk has been reduced.
- Map controls to NIST CSF 2.0, or to another framework already in use, and keep evidence that the control still addresses the risk. I have not produced that mapping.

## Lessons Learned

This exercise helped me understand that a GRC dashboard is a register, not a result. Twelve risks, 35 controls, and four treatments tell me the platform is populated. They do not tell me the controls work.

A control can be Operating and still score 1/5. A review date in the past is a finding even when the rest of the row looks tidy.

## Project Files

[![GRC practice lab – page 1 preview](assets/grc-practice-lab-control-register-mapping-and-lifecycle-preview.png)](grc-practice-lab-control-register-mapping-and-lifecycle.pdf)

[📄 View the full PDF](grc-practice-lab-control-register-mapping-and-lifecycle.pdf) — my six-page lab write-up of the dashboard counts, the six lifecycle controls, their maturity scores, and the review dates.
