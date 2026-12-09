# Cryptography and secure web questions

Portfolio project 06, written questions. Original course label: filed with Maxim Nyansa Week 7. File properties name me, and the creation date is 9 October 2026.

## Overview

My seven-page answer file covers symmetric and asymmetric encryption, checks before an online payment, the browser path for an HTTPS address, and how WhatsApp describes message encryption. Questions 1 and 3 are screenshot pages. Text extraction returned no words for those two questions, so I do not summarise them here.

## Objective

Answer the set questions on encryption and on secure use of the web, with a short scenario and, where the page is an image, a screenshot.

## Approach

The readable answers use a staff IT auditor and a senior IT auditor as the two parties, then a browser request to `https://blinkscollege.com`, then a description of WhatsApp and the Signal Protocol. This is coursework explanation. It is not a test of those systems.

## Key Findings

- Symmetric encryption, in my answer, uses one secret to encrypt and to decrypt. In the scenario the staff auditor encrypts a file with a passphrase and sends the passphrase with the file, so someone who intercepts both can read it.
- Asymmetric encryption uses two keys. The senior auditor keeps the private key and gives the staff auditor the public key. The staff auditor encrypts with the public key. The senior auditor decrypts with the private key.
- Before paying online, I check HTTPS, the certificate issue and expiry dates, the domain, and the payment mechanism. HTTPS protects data in transit.
- The browser sequence I wrote for `https://blinkscollege.com` is: enter the URL, resolve DNS, establish the connection, send the request, process it, receive the response, render the page, and record the activity. A GET request can include the path, browser information, cookies, and other headers.
- The WhatsApp answer describes the Signal Protocol as four steps: a key pair generated on the device, encryption with the recipient’s public key before the message leaves the phone, servers that forward ciphertext without the private key, and decryption on the recipient’s phone. The Double Ratchet changes keys after every message.

## Recommendations

I do not add a site review on top of these study checks. The payment checks are: verify HTTPS, the certificate dates, the domain, and the payment mechanism.

## Challenges and Limitations

Questions 1 and 3 are images. I do not describe them, because the extracted text is empty.

## Lessons Learned

This exercise helped me put a shared-key exchange and a public-key exchange next to each other in one scenario, and then follow one HTTPS address from the URL bar to the rendered page.

## Skills Demonstrated

Writing a plain explanation of shared-key and public-key encryption, of what a browser does with an HTTPS URL, and of end-to-end messaging as the Signal Protocol describes it.

## Project Files

[![Cryptography and secure web Q&A – page 1 preview](assets/cryptography-and-secure-web-qa-preview.png)](cryptography-and-secure-web-qa.pdf)

[📄 View the full PDF](cryptography-and-secure-web-qa.pdf) — my seven-page answer file. Questions 1 and 3 are images and are not described on this page.
