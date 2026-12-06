# Password Hashing and Salting

> How passwords should be stored and how password-related evidence can be interpreted.

*Last updated: 2026-12-06*

## Hashing versus encryption

Password storage should normally use a dedicated password-hashing function rather than reversible encryption. A password verifier stores a derived value and parameters, not the original password.

General-purpose hashes such as MD5 and SHA-1 are unsuitable for password storage because they are too fast and have known weaknesses for this purpose.

## Salts

A salt is a unique random value associated with a password hash. It prevents identical passwords from automatically producing identical stored values and makes precomputed rainbow-table attacks less useful.

A salt is not a secret. It is normally stored alongside the derived password hash.

## Recommended algorithms

- Argon2id: modern memory-hard password hashing choice.
- scrypt: memory-hard password-based key derivation.
- bcrypt: established password hashing algorithm.
- PBKDF2: configurable iteration-based key derivation.

Use current security guidance and appropriate work factors for the deployment environment.

## Forensic relevance

Password databases may contain usernames, salts, algorithm identifiers and derived hashes. Preserve the original database, record its hash and restrict access to extracted credentials. Do not publish recovered passwords or sensitive authentication material.

## Investigation checklist

1. Identify the source and format of the password database.
2. Acquire a read-only copy where possible.
3. Calculate a cryptographic hash.
4. Identify the hashing algorithm and parameters.
5. Record whether salts are present.
6. Protect the extracted data.
7. Document the limits of any password assessment.

## Lab observations

- Sample format:
- Hash algorithm:
- Salt present:
- Work factor/parameters:
- Tool used:
- Observations:
- Security limitations:

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
