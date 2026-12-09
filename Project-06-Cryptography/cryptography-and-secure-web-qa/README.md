# Cryptography and secure web questions

Portfolio project 06, written questions. Original course label: filed with Maxim Nyansa Week 7. The PDF properties record the author as James Ackah Blay and the creation date as 9 October 2026.

## Overview

James Ackah-Blay’s seven-page answer file covers symmetric and asymmetric encryption, checks before an online payment, the browser path for an HTTPS address, and how WhatsApp describes message encryption. Questions 1 and 3 are screenshot pages. Text extraction returned no words for those two questions, so they are not summarised here.

## Objective

Answer the set questions on encryption and on secure use of the web, with a short scenario and, where the page is an image, a screenshot.

## Approach

The readable answers use a staff IT auditor and a senior IT auditor as the two parties, then a browser request to `https://blinkscollege.com`, then a description of WhatsApp and the Signal Protocol. This is coursework explanation. It is not a test of those systems.

## Key Findings

- Symmetric encryption, in his answer, uses one secret to encrypt and to decrypt. In the scenario the staff auditor encrypts a document with a passphrase and sends the passphrase with the document, so someone who intercepts both can read it.
- Asymmetric encryption uses two keys. The senior auditor keeps the private key and gives the staff auditor the public key. The staff auditor encrypts with the public key. The senior auditor decrypts with the private key.
- Before paying online, the answer says to confirm HTTPS, check the certificate issue and expiry dates, look for a misleading domain, and confirm a secure payment system. HTTPS is described as protecting data in transit.
- The browser sequence he wrote for `https://blinkscollege.com` is: enter the URL, resolve DNS, establish the connection, send the request, process it, receive the response, render the page, and record the activity. A GET request can include the path, browser information, cookies, and other headers.
- The WhatsApp answer describes the Signal Protocol as four steps: a key pair generated on the device, encryption with the recipient’s public key before the message leaves the phone, servers that forward ciphertext without the private key, and decryption on the recipient’s phone. The Double Ratchet is described as changing keys after every message.

## Recommendations

The file does not list recommendations beyond the checks in the payment answer: verify HTTPS, the certificate dates, the domain, and the payment mechanism. Those are study points, not findings from a site review.

## Files

- [cryptography-and-secure-web-qa.pdf](cryptography-and-secure-web-qa.pdf) — the seven-page answer file. Questions 1 and 3 are images and are not described on this page.

## Skills Demonstrated

Writing a plain explanation of shared-key and public-key encryption, of what a browser does with an HTTPS URL, and of end-to-end messaging as the Signal Protocol describes it.
