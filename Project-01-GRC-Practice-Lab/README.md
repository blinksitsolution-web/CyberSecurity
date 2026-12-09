# GRC practice lab: control register, mapping, and lifecycle

Portfolio project 01. Original course label: Maxim Nyansa Week 1, GRC fundamentals, 5–9 October 2026.

## Overview

James Ackah-Blay wrote a six-page lab note on 8 October 2026 after using the GRC Practice Lab. The file properties name him as the author. The PDF contains two overlapping write-ups of the same exercise. This page states the figures once.

The note is an individual coursework write-up. It is not an assessment of a named organisation.

## Objective

Record what the lab dashboard showed for risks, controls, treatments, and the control lifecycle, and explain how a control’s stage differs from its maturity score. The note also says a control register should connect controls to recognised frameworks.

## Approach

He read the dashboard counts and the lifecycle view, then wrote up the six displayed controls, their stages, owners, review dates, and maturity scores. NIST Cybersecurity Framework 2.0 is named as an example of a framework a control can be mapped to. The note does not present a completed mapping.

## Key Findings

The dashboard counts in the write-up are 12 risks, 35 controls, 4 treatment records, and 6 lifecycle records, one control in each stage:

| Stage | Control named in the write-up | Maturity |
| --- | --- | --- |
| Proposed | Encrypted backups with quarterly restore testing | 1/5 |
| Designed | Review user access rights and enforce least-privilege permissions | 2/5 |
| Implemented | Security awareness training and phishing simulations | 2/5 |
| Operating | Multi-factor authentication for privileged and customer-facing access | 1/5 |
| Monitoring | Centralized SIEM with 24/7 monitoring and alerting | 1/5 |
| Retired | Legacy FTP file transfer restriction | 3/5 |

Three of those scores are 1/5, two are 2/5, and one is 3/5. The write-up averages the six displayed scores at 1.67 out of 5 and says that average is not, by itself, proof that a control is ineffective.

Review dates shown on the dashboard include 1 September 2026 for the proposed backup control, 30 October 2026 for the user-access and SIEM controls, 15 November 2026 for multi-factor authentication, and 1 December 2026 for security awareness training. Relative to the write-up date of 8 October 2026, the 1 September 2026 backup review was already past.

The write-up states an evidence limit: the screenshot supports the dashboard and the six lifecycle records. A separate Control Register screenshot would be required to verify ten new controls and a mapping of each to at least two frameworks. That verification is not in the PDF. The six lifecycle rows are not treated as the full set of 35 controls.

## Recommendations

The write-up’s own lessons are the actions it points to:

- Check overdue reviews and update the control record. The proposed backup control’s review date had already passed.
- Keep a stage, an owner, and a review date on each control. A lifecycle stage and a maturity score are different facts.
- Do not treat dashboard counts as evidence that every risk has a control or that a treatment has reduced risk.
- Map controls to a framework such as NIST CSF 2.0, and keep evidence that the control still addresses the risk. The PDF does not contain that mapping.

## Files

- [grc-practice-lab-control-register-mapping-and-lifecycle.pdf](grc-practice-lab-control-register-mapping-and-lifecycle.pdf) — six-page write-up dated 8 October 2026, with dashboard counts, six lifecycle rows, maturity scores, and the evidence limit above.

## Skills Demonstrated

Reading a GRC dashboard, separating a control’s lifecycle stage from its maturity score, noticing an overdue review date, and stating what a screenshot does not prove.
