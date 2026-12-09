# Cryptography

Portfolio project 06. Original course label: Maxim Nyansa Week 7, cryptography, November 2026. The written questions were filed with this week; the PDF date is 9 October 2026.

## Overview

James Ackah-Blay’s cryptography work in this folder is two pieces. One is a seven-page written answer on encryption, HTTPS, and messaging. The other is a local programming assignment: a Caesar breaker, an ECB byte-at-a-time exercise against a local oracle, and the tests and trainee guide that go with them.

He is named as the author of the written PDF and as the trainee on the assignment. Neither piece is a test of a live system.

## Objective

Explain symmetric and asymmetric encryption, what to check before an online payment, and how a browser fetches an HTTPS page. On the assignment, recover a known Caesar plaintext and show an ECB padding-oracle style attack only against the local script.

## Approach

The written PDF is answers plus screenshots. Questions 1 and 3 are image pages. Their text did not extract, so this summary does not describe those images. Questions 2, 4, and 5 have readable text.

The assignment is Python in `assignment-01-crypto-fundamentals`, with answers written out, a step-by-step guide, and a five-page trainee PDF. Tests run with pytest. The ECB script talks to its own local oracle. It is not aimed at a host.

## Key Findings

From the readable pages of the written PDF, dated in the file properties as 9 October 2026:

- Symmetric encryption uses one secret for both directions. The answer’s scenario is a staff IT auditor sending a document to a senior IT auditor and also sending the passphrase. The answer points out that anyone who intercepts the package and the key can read the document.
- Asymmetric encryption uses a public key and a private key. In the same scenario the senior auditor generates both keys, gives out the public key, and decrypts with the private key.
- Before an online purchase the answer says to check that the address uses HTTPS, that the certificate’s issue and expiry dates are valid, that the domain is not misleading, and that the site uses a secure payment system. HTTPS is described as encryption in transit.
- The browser path given for `https://blinkscollege.com` is: enter the URL, resolve DNS, establish the connection, send the request (a GET can carry the path, browser information, cookies, and other headers), process the request, receive the response, render the page, and record the activity.
- WhatsApp is described as using the Signal Protocol: a device key pair, encryption with the recipient’s public key before the message leaves the device, servers that route ciphertext, decryption with the recipient’s private key, and the Double Ratchet changing keys after each message.

From the assignment, dated 16 November 2026:

- The Caesar ciphertext `XLMW MW E WIGVIX QIWWEKI` decrypts at shift 4 to `THIS IS A SECRET MESSAGE`. `caesar.py` scores all 25 shifts. Shift 4 scores 47.51, ahead of the next candidate.
- The ECB exercise uses the local oracle and the command flag `--secret SECRETS`. The expected result in the answers is `secret_length=7`, `recovered=b'SECRETS'`, and `match=True`.
- Six pytest tests cover the Caesar scoring and the ECB recovery.

The trainee PDF still tells the reader to `cd week-07-cryptography/assignment-01-crypto-fundamentals`. The folder in this repository is `Project-06-Cryptography/assignment-01-crypto-fundamentals`. The PDF was not regenerated. Screenshot lines in that guide are empty until a terminal capture is added.

## Recommendations

The assignment’s own limits, which the answers already state:

- Do not copy a published AES key into the exercise.
- Do not point the ECB script at a real host. The demonstration is the local oracle only.
- Treat the written answers as coursework explanations. They are not a review of WhatsApp, of blinkscollege.com, or of a payment site.

## Files

- [cryptography-and-secure-web-qa/cryptography-and-secure-web-qa.pdf](cryptography-and-secure-web-qa/cryptography-and-secure-web-qa.pdf) — seven-page written answers. Questions 2, 4, and 5 are summarised above. Questions 1 and 3 are screenshots.
- [cryptography-and-secure-web-qa/README.md](cryptography-and-secure-web-qa/README.md) — the same written piece, in the folder that holds the PDF.
- [assignment-01-crypto-fundamentals/](assignment-01-crypto-fundamentals/) — Caesar and ECB scripts, answers, the assignment text, the step-by-step guide, tests, and the trainee PDF.

## Skills Demonstrated

Explaining symmetric and asymmetric keys, certificate checks, and an HTTPS request path in his own words, and demonstrating a Caesar brute force and a local ECB byte-at-a-time recovery with tests.
