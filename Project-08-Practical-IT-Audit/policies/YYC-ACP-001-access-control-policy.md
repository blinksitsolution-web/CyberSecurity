# YYC-ACP-001 Access Control Policy

| | |
| --- | --- |
| Document | Access Control Policy |
| Policy ID | YYC-ACP-001 |
| Version | 0.9 |
| Status | Draft. Management review required. Not approved. Not effective. |
| Policy owner | [IT / System Owner] |
| GRC custodian | GRC / Compliance Function |
| Approval authority | [CEO / Authorized Management] |
| Effective date | [To be assigned upon approval] |
| Review cycle | At least annually and after material changes |
| Systems | Microsoft 365; YESYOUCAN Adverse Platform (LMS and Finance), as applicable |
| Nature | Training-scenario policy for the YesYouCan CyberSecure Project 6 internship simulation. Not a policy of an employer. |

This markdown follows the PDF of the same version. Bracketed text is still a placeholder in the source.

## Controlled document notice

This document is a proposed policy for management review. It does not establish historical audit criteria, constitute evidence of implemented controls, or authorize production-system changes. Requirements become binding only after formal approval, communication, and the stated effective date.

## 1. Purpose

Establish mandatory requirements to ensure access to corporate identities, applications and information is authorized, traceable, restricted to business need, and removed promptly when no longer required. The policy addresses the selected ITGC audit areas: Microsoft 365 provisioning and deprovisioning, MFA and privileged access; and Adverse Platform authentication, session security and RBAC.

## 2. Scope

Applies to employees, contractors, interns, service providers, administrators, guest accounts, and non-human or service identities with access to Microsoft 365 or the YESYOUCAN Adverse Platform, including LMS and Finance modules. The policy applies regardless of location or device. Exceptions and tenant-specific technical limitations must be documented and risk-assessed.

## 3. Governance and accountability

| Role | Accountability |
| --- | --- |
| Executive / Authorized Management | Approve the policy, risk exceptions and material access deviations. |
| System / Data Owners | Approve access based on business need, define roles and review assigned access. |
| Microsoft 365 / Platform Administrators | Implement approved provisioning, account security, logging and access removal; retain system records. |
| GRC / Compliance | Maintain the policy and risk mappings, coordinate access reviews and exception tracking. |
| Information Security | Define security standards, monitor authentication risks and support incident escalation. |
| Internal IT Audit | Independently evaluate design and operation; does not own or approve production controls. |
| All users | Protect credentials, use assigned identities and report suspected compromise promptly. |

## 4. Access control principles

- Unique user identities must be used for traceability. Shared interactive accounts are prohibited unless a documented exception is approved.
- Access shall be based on least privilege and need to know, using role-based assignment where supported.
- Access requesters and approvers must be different persons where practical. Self-approval is prohibited for privileged access.
- Access decisions must be evidenced before activation. Emergency exceptions follow a documented retrospective review.
- Administrative and service identities shall be inventoried, uniquely owned and more strictly controlled.

## 5. User provisioning, changes and deprovisioning (M365-ITGC-01)

### 5.1 Provisioning and modifications

- Every new or modified account must have a recorded request stating requester, person or identity, business justification, system, requested role, approval, and effective date.
- A designated business or system owner must approve access prior to implementation. Administrators must implement only what was approved.
- Accounts shall not be activated until required identity verification, access approval and baseline authentication controls are completed.
- Assignments to privileged groups or roles require a separate explicit approval from the designated authority.
- Access changes must be logged with the identity, actor, date and time, and change performed.

### 5.2 Access termination and transfer

- HR, the contracting owner, or an authorized manager must promptly notify administrators of termination, role transfer and contract expiration.
- For involuntary separation or high-risk situations, sign-in access must be blocked at the effective separation time or as directed in the approved offboarding plan.
- For other departures, sign-in must be blocked no later than 24 hours after the effective separation time unless law or a documented risk decision requires a different window.
- Remove privileged roles, groups, sessions and tokens, and application rights as appropriate. Preserve records under approved retention and legal-hold obligations.
- Role transfers require prompt removal of obsolete access and separately approved provisioning of new access.
- Account deletion may follow a separate retention process. A disabled account can still represent completed sign-in deprovisioning when other access is appropriately revoked.

### 5.3 Periodic access review

- System owners shall review privileged access at least quarterly and nonprivileged access at least semiannually. The source PDF prints "nonprivileged" as one word.
- Each review must document population, reviewer, date, exceptions, action owners, and closure evidence.
- Guest and dormant accounts shall be reviewed and removed when business need has ended.

## 6. Multifactor authentication (M365-ITGC-02)

- MFA shall be enforced for privileged identities and all interactive workforce accounts wherever supported, using approved authentication methods.
- Conditional Access, security defaults or other equivalent configured mechanisms may enforce MFA. The method in use must be documented.
- Exclusions, including break-glass accounts, must be explicitly authorized, monitored, restricted and reviewed at least quarterly.
- MFA enrollment, reset and recovery must use verified identity and authorized support procedures.
- Evidence of enforcement shall include the relevant policy configuration, assignments and exclusions, and representative sign-in or test records.

## 7. Privileged access management (M365-ITGC-03)

- Privileged roles, including Global Administrator and application administrator roles, shall be limited to documented operational need.
- Where feasible, administrators shall use separate standard and privileged identities. Privileged accounts shall not be used for routine email or browsing.
- Elevation and permanent assignment must be approved, logged and reviewed. Time-limited eligible access should be used where licensing and capabilities permit.
- At least two appropriately controlled emergency access methods or accounts shall be considered where supported. Any emergency access shall be monitored and reviewed after use.
- System owners shall review privileged assignments at least quarterly and promptly remove access no longer needed.
- Role assignment exports and configuration screenshots must be protected as sensitive records.

## 8. Authentication, password and session security (ADV-ITGC-01)

### 8.1 Password and authentication requirements

- The Adverse Platform shall enforce a minimum password length of 12 characters for locally authenticated human accounts unless the system owner approves an equivalent stronger authentication method or documented exception.
- The platform shall reject commonly used or compromised passwords where supported. Password reuse must be restricted where the technology permits.
- Authentication secrets must not be shared, stored in plaintext or exposed in screenshots and logs.
- MFA must be required for administrator and Finance-privileged interactive accounts where technically supported. Broader enforcement shall be risk-assessed.
- Password reset and account recovery must include an approved identity-verification mechanism.

### 8.2 Failed authentication attempts and account lockout

- The platform shall limit repeated authentication attempts using lockout, throttling or an equivalent control.
- Proposed baseline: after 10 consecutive failed attempts on an account, restrict further authentication for at least 15 minutes or enforce equivalent protective throttling.
- Events must be logged with account identifier, time, result and relevant security context, without recording passwords.
- Security owners must periodically review lockout exceptions, bypasses and unusual failure patterns.

### 8.3 Session management

- Proposed baseline: administrator and Finance-privileged sessions must expire after no more than 15 minutes of inactivity. Other authenticated sessions expire after no more than 30 minutes unless a risk-approved exception applies.
- Logout and administrator-initiated account disablement shall invalidate relevant sessions where technically supported.
- Session tokens must be protected through secure transport and appropriate token and cookie settings. Session identifiers must not appear in exported audit evidence.
- Actual configured settings and authorized functional tests must support any conclusion that timeouts and lockouts operate effectively.

## 9. Role-based access control (ADV-ITGC-02)

- The Platform Owner shall maintain a role-permission matrix covering student, instructor, LMS administration, Finance, platform administration and other applicable roles.
- Role assignments shall be based on approved job duties, least privilege and the documented role-permission matrix.
- Incompatible duties, such as proposing and approving sensitive financial configuration changes, must be segregated or subject to an approved compensating review.
- Direct permission overrides must be restricted, logged, justified and reviewed.
- New or changed access must be validated using appropriate accounts or controlled role tests without exposing actual student information.

## 10. Monitoring, evidence and record retention

- Relevant user lifecycle, role-change, authentication and privileged activities shall be recorded where supported, with synchronized time sources.
- Control owners shall retain policy approvals, access tickets, role matrices, review certifications, configuration exports and relevant logs in approved repositories.
- Default proposed retention for access-control evidence is at least 12 months unless applicable law, contractual obligations, platform limitations or approved schedules require otherwise.
- A screenshot captures a point-in-time state and is not, by itself, proof of consistent operation over the review period.
- All access and authentication evidence must be redacted before use in educational environments or external practice labs.

## 11. Exceptions, violations and enforcement

Any exception must record the requirement, affected system, reason, duration, compensating controls, risk owner, approval and review date. Expired exceptions must be reapproved or closed. Suspected access misuse must be escalated under the incident response process. Repeated or material violations may result in access restriction and management action consistent with applicable requirements.

## 12. Review, approval and revision history

| Version | Status | Effective date | Approval |
| --- | --- | --- | --- |
| 0.9 | Proposed for management review | Not effective | Pending |

## Annex 1. IT audit control-to-policy mapping

| Audit ID | Coverage | Core evidence |
| --- | --- | --- |
| M365-ITGC-01 | Sections 4, 5 and 10 | Access request, approval, user lifecycle logs, offboarding records |
| M365-ITGC-02 | Section 6 | MFA configuration, inclusion and exclusion lists, sign-in records |
| M365-ITGC-03 | Section 7 | Role assignments, approvals, quarterly review |
| ADV-ITGC-01 | Section 8 | Authentication and session settings, approved functional tests, logs |
| ADV-ITGC-02 | Section 9 | Role matrix, role assignments, permission tests |

## Annex 2. Proposed technical values requiring approval

| Setting | Proposed requirement | Decision |
| --- | --- | --- |
| Local password minimum | 12 characters | Approve / revise |
| Failed login attempts | 10 consecutive failures | Approve / revise |
| Lockout or throttling | 15 minutes minimum, or equivalent | Approve / revise |
| Privileged session timeout | 15 minutes of inactivity maximum | Approve / revise |
| Standard session timeout | 30 minutes of inactivity maximum | Approve / revise |
| Privileged access review | Quarterly | Approve / revise |
| Other access review | Semiannually | Approve / revise |
| Offboarding sign-in block | At separation for high risk; otherwise within 24 hours | Approve / revise |

PDF: [YYC-ACP-001-access-control-policy.pdf](YYC-ACP-001-access-control-policy.pdf)
