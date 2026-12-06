# Cryptography and Hashing

> Notes on encryption, cryptographic hashes, password storage and integrity verification.

*Last updated: 2026-12-06*

## Core concepts

Encryption protects confidentiality by transforming readable data into ciphertext. Hashing produces a fixed-length digest used for integrity checking. These are different operations and should not be confused.

A digital signature uses asymmetric cryptography to support authenticity and integrity. A password hash is designed for secure password verification, not general file encryption.

## DFIR relevance

Hashes help identify files, verify forensic copies and compare evidence across collection and analysis. Encryption may protect evidence, but it can also prevent investigators from accessing relevant data. Record the algorithm and the exact object that was hashed.

## Related notes

See the AES and password security documents in this directory.

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
