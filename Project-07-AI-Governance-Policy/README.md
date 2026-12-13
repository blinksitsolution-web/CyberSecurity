# AI use, governance, and security policy

Portfolio project 07. Filed here with Maxim Nyansa Week 11. The policy is version 1.0, effective 10 October 2026, next review 10 October 2027.

## Problem

State requirements for secure and accountable use of AI, including generative tools, by people who handle organisational information.

## Scope

A 37-page internal policy, status “Internal - (Submission-Ready)”. Document control and the file properties name the owner as Compliance / Information Security. My name is not on the policy. The text does not say it is a group paper, so I do not call it one and I do not call it my sole-authored policy.

Section 34 records approvals dated 10 October 2026. I do not repeat those names here. Appendix forms still contain bracketed placeholders such as `[Insert Date]` and `Approve / Reject`. They are templates.

## Method

Read the policy as requirements: governance, use, risk scoring, testing, and the appendices. I have no evidence in this folder that the requirements have been operated.

## Frameworks

Section 33 says the policy should be aligned, where applicable, with ISO/IEC 27001:2022, ISO/IEC 27002:2022, ISO/IEC 42001:2023, ISO/IEC 23894, the NIST AI Risk Management Framework, the NIST Cybersecurity Framework, and applicable law. That list is an alignment statement. It is not a completed control mapping.

## Key findings

- An AI Oversight Committee, chaired by an executive sponsor, meets at least quarterly and after a serious incident.
- Eight lifecycle stages: proposal and classification, security and privacy assessment, design and data approval, independent testing, authorization, controlled deployment, monitoring and periodic review, and retirement or replacement. Production deployment may not skip the approval gate.
- Minimum reviews: critical and high-risk systems at least quarterly, moderate-risk at least every six months, low-risk annually, and sooner after an incident, a provider change, or a material model change.
- Security testing shall cover prompt injections, jailbreaks, malicious files, data exfiltration, insecure output handling, model poisoning, model theft, excessive agency, exposed API keys, and insecure third-party plugins.
- Risk score is likelihood times impact, each from 1 to 5. Bands are 1–4 Low, 5–9 Moderate, 10–16 High, and 17–25 Critical. The ratings are labelled illustrative starting estimates, not measured incident frequencies.
- Appendix A’s illustrative scores include unauthorized disclosure of organisational information at 3 times 4, score 12, and inappropriate processing of personal data at 2 times 4, score 8. Other Appendix A rows are accuracy 9, access control 8, third party 9, intellectual property 6, compliance 8, operational 9, reputational 8, and ethical 8.
- Section 35 has a second illustrative table. Rows there include a hallucinated answer at 4 times 3, score 12, and prompt injection at 4 times 4, score 16.
- Prohibited examples in Appendix C include putting confidential information into an unapproved AI service, entering passwords or API keys, uploading customer personal data without authorization, and using AI output for a high-impact decision without review.
- Appendix D is an inventory template. The sample rows are Enterprise Assistant, Code Assistant, and Customer Support Bot, with `[Insert Date]` review dates. They are not a record of systems in use.

## Files

- [ai-use-governance-and-security-policy.pdf](ai-use-governance-and-security-policy.pdf) — version 1.0, 37 pages, effective 10 October 2026.
