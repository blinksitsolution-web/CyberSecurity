# Cryptography

Portfolio project 06. Original course label: Maxim Nyansa Week 7, cryptography, November 2026. I filed the written questions with this week; the file date is 9 October 2026.

## Overview

This folder holds two pieces of my cryptography work. One is a seven-page written answer on encryption, HTTPS, and messaging. The other is a local programming assignment: a Caesar breaker, an ECB byte-at-a-time exercise against a local oracle, and the tests and trainee guide that go with them.

The written file and the trainee guide both name me. Neither piece is a test of a live system.

## Objective

Explain symmetric and asymmetric encryption, what to check before an online payment, and how a browser fetches an HTTPS page. On the assignment, recover a known Caesar plaintext and show an ECB byte-at-a-time attack only against the local script.

## Approach

The written file is answers plus screenshots. Questions 1 and 3 are image pages. Text extraction returned no words for those two questions, so I do not describe those images here. Questions 2, 4, and 5 have readable text.

The assignment is Python in `assignment-01-crypto-fundamentals`, with answers written out, a step-by-step guide, and a five-page trainee guide. Tests run with pytest. The ECB script talks to its own local oracle. I do not aim it at a host.

## Key Findings

From the readable pages, dated 9 October 2026:

- Symmetric encryption uses one secret for both directions. In my scenario a staff IT auditor sends a file to a senior IT auditor and also sends the passphrase. Anyone who intercepts the package and the key can read the file.
- Asymmetric encryption uses a public key and a private key. In the same scenario the senior auditor generates both keys, gives out the public key, and decrypts with the private key.
- Before an online purchase I check that the address uses HTTPS, that the certificate’s issue and expiry dates are valid, that the domain is not misleading, and that the site uses a secure payment system. HTTPS encrypts data in transit.
- The browser path I wrote for `https://blinkscollege.com` is: enter the URL, resolve DNS, establish the connection, send the request (a GET can carry the path, browser information, cookies, and other headers), process the request, receive the response, render the page, and record the activity.
- I described WhatsApp as using the Signal Protocol: a device key pair, encryption with the recipient’s public key before the message leaves the device, servers that route ciphertext, decryption with the recipient’s private key, and the Double Ratchet changing keys after each message.

From the assignment, dated 16 November 2026:

- The Caesar ciphertext `XLMW MW E WIGVIX QIWWEKI` decrypts at shift 4 to `THIS IS A SECRET MESSAGE`. `caesar.py` scores all 25 shifts. Shift 4 scores 47.51, ahead of the next candidate.
- The ECB exercise uses the local oracle and `--secret SECRETS`. The result I expect is `secret_length=7`, `recovered=b'SECRETS'`, and `match=True`.
- Six pytest tests cover the Caesar scoring and the ECB recovery.

The trainee guide still tells the reader to `cd week-07-cryptography/assignment-01-crypto-fundamentals`. In this repository the folder is `Project-06-Cryptography/assignment-01-crypto-fundamentals`. I have not regenerated that guide. Screenshot lines in it stay empty until I paste a terminal capture.

## Recommendations

I keep two limits on this work. I do not paste a published AES key into the exercise. I do not point the ECB script at a real host. The written answers are coursework explanations. They are not a review of WhatsApp, of blinkscollege.com, or of a payment site.

## Challenges and Limitations

Questions 1 and 3 are screenshots. I cannot summarise what those images show from the extracted text, so I leave them undescribed. The trainee guide still has the old folder path. I treat the current path as the one that works, and I do not pretend I regenerated the guide.

## Lessons Learned

This exercise helped me understand that sending the key with the ciphertext defeats the encryption, which is the point of the staff-auditor scenario. On the programming side, a local oracle is enough to show the ECB byte-at-a-time pattern. Aiming that script at someone else’s host would be a different act, and I do not do it here.

## Skills Demonstrated

Explaining symmetric and asymmetric keys, certificate checks, and an HTTPS request path in my own words, and demonstrating a Caesar brute force and a local ECB byte-at-a-time recovery with tests.

## Project Files

[![Cryptography and secure web Q&A – page 1 preview](cryptography-and-secure-web-qa/assets/cryptography-and-secure-web-qa-preview.png)](cryptography-and-secure-web-qa/cryptography-and-secure-web-qa.pdf)

[📄 View the full PDF](cryptography-and-secure-web-qa/cryptography-and-secure-web-qa.pdf) — my seven-page written answers. Questions 2, 4, and 5 are summarised above. Questions 1 and 3 are screenshots.

- [cryptography-and-secure-web-qa/README.md](cryptography-and-secure-web-qa/README.md) — the same written piece, in the folder that holds the file.
- [assignment-01-crypto-fundamentals/](assignment-01-crypto-fundamentals/) — Caesar and ECB scripts, answers, the assignment text, the step-by-step guide, tests, and the trainee guide.
