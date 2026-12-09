# YYC-FIN-002 Financial Application Controls and Commission Management Policy

| | |
| --- | --- |
| Document | Financial Application Controls and Commission Management Policy |
| Policy ID | YYC-FIN-002 |
| Version | 0.9 |
| Status | Draft. Management review required. Not approved. Not effective. |
| Policy owner | [Finance / Business Process Owner] |
| GRC custodian | GRC / Compliance Function |
| Approval authority | [CEO / Authorized Management] |
| Effective date | [To be assigned upon approval] |
| Review cycle | At least annually and after material changes |
| Systems | YESYOUCAN Adverse Platform (LMS and Finance) |
| Nature | Training-scenario policy for the YesYouCan CyberSecure Project 6 internship simulation. Not a policy of an employer. |

This markdown follows the PDF of the same version. Bracketed text is still a placeholder in the source. The amounts in Annex 1 are illustrative and are not commission rates.

## Controlled document notice

This document is a proposed policy for management review. It does not establish historical audit criteria, constitute evidence of implemented controls, or authorize production-system changes. Requirements become binding only after formal approval, communication, and the stated effective date.

## 1. Purpose

Establish management requirements for approving, configuring, changing, calculating, monitoring and reconciling commissions and transaction-related fees in the YESYOUCAN Adverse Platform. This policy is designed to address the internship audit area ADV-ITAC-01, Commission Configuration and Calculation, without assuming the live system currently meets these requirements.

## 2. Scope

Applies to Finance module personnel, platform administrators, application developers, business owners, payment operations and anyone authorized to propose, approve, configure or review commission and fee settings. Includes percentage and fixed-amount structures, commission values, processor fees, transaction processing, refunds and adjustments, and relevant financial reports where implemented.

## 3. Definitions

| Term | Meaning |
| --- | --- |
| Commission type | The calculation method, for example percentage or fixed amount. |
| Commission value | The approved rate or fixed monetary amount associated with a method. |
| Fee schedule | Version-controlled approved table of applicable rates, limits, channels and effective dates. |
| Commission base | The authorized transaction amount to which a percentage applies, excluding or including taxes and discounts as defined in approved rules. |
| Control owner | The manager accountable for design and execution of a specific financial control. |
| Adjustment | Authorized correction, refund, reversal or manual override to a transaction or fee. |

## 4. Governance, approval and segregation of duties

| Role | Accountability |
| --- | --- |
| Finance / Business Process Owner | Owns fee schedules, calculation rules and reconciliation; approves changes within delegation. |
| Platform / Application Administrator | Implements approved configuration; produces configuration and change evidence. |
| System / Application Owner | Oversees system security, availability and version management. |
| GRC / Compliance | Maintains risk and control mapping, monitors exceptions and remediation. |
| Executive / Designated Approver | Approves materially significant rate decisions and policy exceptions under the authority matrix. |
| IT Audit | Independently tests application controls and reports substantiated findings. |

- No individual may both initiate and finally approve a material commission rate change without an approved compensating control.
- Configuration write access shall be restricted to authorized roles, with individual accountability.
- Fee schedule approval must be evidenced before the effective configuration change.

## 5. Approved commission schedule and business rules

- Finance shall maintain one controlled, versioned fee schedule defining product or transaction category, commission type, value, currency, calculation base, rounding, effective date, and required approvals.
- No commission type or value may be introduced or changed based only on a verbal request.
- Rates and calculation methods must reflect an applicable approved contract, price list, or management authorization.
- Fee schedules must distinguish platform commissions from third-party payment processor fees and other charges.
- Any exceptions, promotions, discounts or waived fees must be documented with effective periods and authorizing roles.

## 6. Commission type configuration: percentage or fixed amount

- For each applicable transaction category, the configuration must explicitly indicate whether the commission is percentage-based or fixed-amount.
- A percentage commission must apply only to the approved transaction base. The calculation must not unintentionally double-count fees or taxes.
- A fixed-amount commission must be a defined monetary amount with a currency and approved rules for small-value transactions, refunds and insufficient balances.
- The configured type must match the currently effective, approved fee schedule.
- When the platform supports both methods, changes from percentage to fixed amount or the reverse require documented business approval and testing.

## 7. Commission value, platform commission and processor fees

- Commission values must be entered and maintained exactly as authorized. Units (percentage versus amount), decimal precision and currency must be explicit.
- Any configured minimum, maximum or cap must be included in the approved rule set and tested.
- Payment processor fees must be distinguished from the platform commission and based on verified processor terms, including any fixed-per-transaction components where applicable.
- Default rates, category-specific rates and overrides must have a documented order of precedence.
- Finance must review current live commission and fee configuration at least quarterly and upon material pricing changes.

## 8. Financial configuration changes

- Every commission or fee change must have a change record showing request, business reason, affected parameter, previous value, new value, effective time, testing evidence and approval.
- A separate authorized reviewer must approve the new configuration before deployment, except for documented emergency changes subsequently reviewed.
- Changes must be tested in an approved non-production environment where feasible before production deployment.
- The administrator must capture a post-change configuration record, and Finance must verify that the live value matches the approved schedule.
- Material changes shall be subject to rollback plans and monitoring after release.

## 9. Automated commission calculation and transaction integrity

- For approved transactions, calculated fees shall use the correct type, value, base amount, currency and rounding method.
- The application shall protect against unauthorized duplicate charging and reconcile charge and refund events to source transaction identifiers.
- Refunds, reversals and partial payments shall be handled according to documented, approved business rules.
- Any manual correction or overridden fee must be recorded with actor, reason, authorization and transaction reference.
- Transaction records should preserve the fee-rule version effective at processing time, or an equivalent traceability mechanism.
- Financial reports must distinguish gross value, platform commission, processor fee, adjustment and net settlement when those amounts are applicable.

## 10. Reconciliation, monitoring and exception management

- Finance shall perform a documented reconciliation at least monthly between platform transaction records and relevant processor or settlement records, subject to actual transaction volumes and business risks.
- Exceptions must be investigated, assigned to an owner, corrected or escalated, and tracked to closure.
- Unexpected changes to fee settings, privileged access to configuration, transaction anomalies and large reversals should be reviewed under an approved monitoring process.
- Management shall retain evidence of review, sign-off and timely remediation of identified discrepancies.

## 11. Evidence and retention

- Required evidence includes fee schedule approvals, change tickets, configuration exports or screenshots, application test cases, actual transaction calculations, processor statements and reconciliation records as applicable.
- Finance shall maintain sufficient records to independently reconstruct selected fee calculations and determine which rules applied at the transaction date.
- Evidence must be retained under the approved finance retention schedule and applicable legal and tax requirements. The proposed minimum for internal change and control testing artefacts is 12 months unless longer retention is required.
- Never expose real payment account numbers, personal transaction information, credentials or API keys in internship submissions or external learning systems.

## 12. Exceptions and violations

Fee or approval exceptions must identify the affected product or channel, business justification, compensating control, authorizer, effective period and review date. Unauthorized configuration changes or inaccurate charges must be escalated to Finance and Information Security as appropriate, and affected customers or transactors handled according to approved procedures.

## 13. Review, approval and revision history

| Version | Status | Effective date | Approval |
| --- | --- | --- | --- |
| 0.9 | Proposed for management review | Not effective | Pending |

## Annex 1. Commission calculation rules (illustrative only)

These computations illustrate test logic and do not represent actual YESYOUCAN commission rates. The auditor must first obtain the approved fee schedule and inspect the current live configuration.

| Scenario | Approved rule (example only) | Independent calculation |
| --- | --- | --- |
| Percentage | 2.00% of a $200.00 eligible transaction base | $200.00 × 0.02 = $4.00 |
| Fixed amount | $3.50 per eligible transaction | $3.50 |
| Combined display | Platform fee $4.00, processor fee $2.90 (hypothetical) | Present as separate lines. Avoid double-counting. |

## Annex 2. IT audit control-to-policy mapping

| Audit subarea | Policy sections | Potential supporting records |
| --- | --- | --- |
| Platform commission configuration | 5, 7, 8 | Approved fee schedule, configuration record, approvals |
| Commission type: percent or fixed | 5, 6, 8 | Approved type, configuration export, change history |
| Commission value | 5, 7, 8 | Approved amount or rate, and post-change verification |
| Payment processor fee | 5, 7, 10 | Processor agreement, settings, settlement reconciliation |
| Commission calculation accuracy | 6, 9, 10 | Transactions, independent recalculation, exception follow-up |

## Annex 3. Mandatory commission rule register (complete on approval)

| Field | Required approved value |
| --- | --- |
| Business transaction category | [Define] |
| Commission type | [Percentage / fixed] |
| Commission value and currency | [Approved value] |
| Eligible calculation base | [Define] |
| Rounding method | [Define] |
| Processor fee treatment | [Define] |
| Effective from / through | [Dates] |
| Approving authority | [Role and approval reference] |

PDF: [YYC-FIN-002-financial-application-controls-policy.pdf](YYC-FIN-002-financial-application-controls-policy.pdf)
