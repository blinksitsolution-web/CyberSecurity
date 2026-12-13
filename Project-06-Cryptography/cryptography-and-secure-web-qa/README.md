# Cryptography and secure web questions

Portfolio project 06, written questions. Filed with Maxim Nyansa Week 7. File properties name James Ackah Blay. The creation date is 9 October 2026. The file is seven pages.

## Problem

Answer the set questions on symmetric and asymmetric encryption, checks before an online payment, the browser path for an HTTPS address, and how WhatsApp describes message encryption.

## Scope

Coursework explanation. It is not a test of WhatsApp, of blinkscollege.com, or of a payment site. Questions 1 and 3 are screenshot pages. Text extraction returned no words for those two questions, so they are not summarised here.

## Method

The readable answers use a staff IT auditor and a senior IT auditor as the two parties, then a browser request to `https://blinkscollege.com`, then a description of WhatsApp and the Signal Protocol.

## Frameworks

No control framework is applied. The answers discuss symmetric and asymmetric keys, HTTPS and certificates, and the Signal Protocol, including the Double Ratchet.

## Key findings

From the readable pages:

- Symmetric encryption, in the answer, uses one secret to encrypt and to decrypt. The staff auditor encrypts a file with a passphrase and sends the passphrase with the file, so someone who intercepts both can read it.
- Asymmetric encryption uses two keys. The senior auditor keeps the private key and gives the staff auditor the public key. The staff auditor encrypts with the public key. The senior auditor decrypts with the private key.
- Before paying online, the answer checks HTTPS, the certificate issue and expiry dates, the domain, and the payment mechanism. HTTPS protects data in transit.
- The browser sequence written for `https://blinkscollege.com` is: enter the URL, resolve DNS, establish the connection, send the request, process it, receive the response, render the page, and record the activity. A GET request can include the path, browser information, cookies, and other headers.
- The WhatsApp answer describes the Signal Protocol as a device key pair, encryption with the recipient’s public key before the message leaves the device, servers that route ciphertext, decryption with the recipient’s private key, and the Double Ratchet changing keys after each message.

## Files

- [cryptography-and-secure-web-qa.pdf](cryptography-and-secure-web-qa.pdf) — the seven-page answer file. Questions 1 and 3 are images and are not described on this page.
