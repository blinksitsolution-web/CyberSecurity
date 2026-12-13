# Advisory memo

| | |
| --- | --- |
| To | The directors, SikaStack Ltd (fictional company) |
| From | The writer of this portfolio exercise |
| Date | 9 December 2026 |
| Subject | What to fix before telling a buyer you are ready for a security review |
| Status | Portfolio exercise. Not an engagement letter. Not legal advice. Not an audit opinion. SikaStack Ltd is not a client. |

Directors,

You asked what to put in front of a buyer who wants comfort on security and on Ghana's Data Protection Act, 2012 (Act 843), before any formal audit. This note answers from the scenario recorded for this exercise. I have not seen your systems. The technical list below comes from a synthetic account built to match that scenario, not from your AWS account. The AWS checks were tested against mocked AWS resources; a live sandbox run is planned. There is no such account, because the company is fictional.

## Do not claim a certification you do not have

Say that you do not have a SOC 2 report and that you are not certified to ISO/IEC 27001. Offer a description of the controls you actually operate, the gaps you know, and the date you expect to close them. A buyer can commission an auditor later. I cannot issue that opinion.

## Register before you describe yourselves as compliant with Act 843

On the scenario, you process customer contact details and invoice data and you have not registered. Section 27(1) and section 46(3), as I read them, require a data controller who intends to process personal data to register. Section 53 prohibits processing by a controller who is not registered. Registration is renewed every two years under section 50 of the text I read, and changes in particulars are notified within fourteen days under section 55. Confirm those sections against the Gazette, and use the Commission's current form. A control matrix does not replace the certificate.

When you apply, section 47 asks for a general description of your security measures. That description should match what the account actually does. Today the scenario does not support a strong description.

## The security gaps I would close first

Section 28 requires reasonable technical and organisational measures, a look at foreseeable risk, and regular checks that the safeguards work. The rehearsal of fifteen checks, file [sikastack-scenario-evidence.json](../Project-10-Compliance-as-Code/examples/sikastack-scenario-evidence.json), failed 14 and passed 1. The pass is "no root access keys", and it only means the simulator reported that field as zero. Ignore it until you export the real account summary.

Close these in the real account, if the scenario is the true position:

1. Turn on MFA for the root user and delete any root access keys.
2. Set an account password policy. The check looks for 14 characters, complexity, an age of at most 90 days, and reuse prevention of 24. If you choose a different standard, write it down and test that standard instead.
3. Require MFA for every person who has a console password. In the rehearsal, `finance-admin` had none.
4. Retire the access key that is older than 90 days, and stop attaching `AdministratorAccess` to a person. Use a narrower role.
5. Turn on all four S3 Block Public Access settings for the account and for `sikastack-invoices`, and turn on default bucket encryption and EBS encryption by default.
6. Create a multi-region CloudTrail that is logging, includes global events, and validates log files. Without a log, you cannot show that the other settings stayed in place.
7. Remove SSH from `0.0.0.0/0`.
8. Protect `main` on `sikastack/billing`: no force-push, no deletion, and at least one approving review.

Each of those checks is mapped in [crosswalk.yaml](../Project-09-Control-Crosswalk/crosswalk.yaml) to section 28, an Annex A control, and a 2017 Trust Services Criterion. The mapping says what the check is for. It does not mean the company meets the whole of section 28.

## Breach notice and access requests need a procedure, not a tool

If you later believe personal data was accessed by someone who was not allowed to have it, section 31 requires notice to the Commission and to the data subject as soon as reasonably practicable. The text I read does not give a 72-hour deadline. Do not copy that figure from the GDPR into your procedure and call it Act 843.

For access and correction, sections 32, 33 and 35 are the duties I would write into a short procedure, including proof of identity before you release data. I read a forty-day outer limit in section 35(10). Confirm that subsection before you promise it to customers.

Section 58 allows you to appoint a data protection supervisor. It is written as "may", not as a duty on every controller. A company of this size can name a director to own the register, the notice, and the breach call, without pretending that person is a statutory officer you were required to hire.

## What I would send the buyer this month

Send the registration status in plain words, the privacy notice, the processor list, and a one-page control table with three columns: control, evidence, gap. Where the evidence is a configuration export, include the time and a SHA-256 hash, which is the habit the check module uses. Do not send a screenshot and call it operating effectiveness for a year. Draft policy YYC-ACP-001, from a separate training audit, makes the same point, and the [test plan](tod-toe-test-plan.md) keeps design and operating effectiveness apart.

I can rehearse the checks again against a synthetic account. I cannot connect them to a real account from this portfolio, and I have not done so.

GRC portfolio exercise, not a client engagement
