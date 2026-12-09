# Cryptography assignment

Portfolio project 06, programming assignment. Original course label: Maxim Nyansa Week 7 cryptography assignment, 16 November 2026.

## Overview

My assignment recovers a Caesar ciphertext and demonstrates an ECB byte-at-a-time attack against a local oracle. The guide names me as the trainee and records Aiyinasi. The guide is dated 16 November 2026.

The work is a study exercise. It is not a claim that a live system was broken.

## Objective

Decrypt `XLMW MW E WIGVIX QIWWEKI` by trying every Caesar shift, and recover a chosen secret from the local ECB oracle, with tests that check both results.

## Approach

`caesar.py` scores each of the 25 shifts for common English words and letter frequency. `ecb_byte_at_a_time.py` queries a local oracle only. Pytest covers both. The step-by-step guide and the trainee PDF walk through the same commands.

Run the tests from this folder:

```bash
python3 -m pytest
```

## Key Findings

- Shift 4 scores 47.51 and decrypts the ciphertext to `THIS IS A SECRET MESSAGE`. The next best score in the answer table is 12.04.
- The ECB command `--secret SECRETS` is expected to report `secret_length=7`, `recovered=b'SECRETS'`, and `match=True`.
- Six tests pass on that behaviour.

The trainee guide still says `cd week-07-cryptography/assignment-01-crypto-fundamentals`. The path in this repository is `Project-06-Cryptography/assignment-01-crypto-fundamentals`. I have not regenerated that guide. Its screenshot lines are blank until I paste a terminal capture.

## Recommendations

I do not paste a published AES key into the exercise, and I do not point the ECB script at a real host.

## Challenges and Limitations

The guide’s `cd` path is stale. I run the tests from the current folder instead. Blank screenshot lines mean I have not attached my own terminal capture yet.

## Lessons Learned

Shift 4 winning by 47.51 against a next-best score of 12.04 is why a scored brute force is enough for this ciphertext. The ECB recovery only counts because the oracle is local and the tests lock the result.

## Skills Demonstrated

A frequency-scored Caesar brute force, a local ECB byte-at-a-time recovery, and tests that lock both results.

## Project Files

[![Lab 07b cryptography assignment – page 1 preview](assets/LAB-07b-crypto-assignment-preview.png)](LAB-07b-crypto-assignment.pdf)

[📄 View the full PDF](LAB-07b-crypto-assignment.pdf) — five-page trainee guide dated 16 November 2026. The `cd` path inside it is the old folder name.

- [ANSWERS.md](ANSWERS.md) — worked answers, the Caesar score table, and the expected ECB result.
- [ASSIGNMENT.md](ASSIGNMENT.md) — the question text for the assignment.
- [STEP-BY-STEP.md](STEP-BY-STEP.md) — the command sequence for the local exercises.
- [caesar.py](caesar.py) — scores the 25 Caesar shifts.
- [ecb_byte_at_a_time.py](ecb_byte_at_a_time.py) — ECB recovery against the local oracle.
- [test_caesar.py](test_caesar.py) and [test_ecb_byte_at_a_time.py](test_ecb_byte_at_a_time.py) — the six tests.
