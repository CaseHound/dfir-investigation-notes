# Class Assignment: Public Key Infrastructure

> Structured study notes for understanding PKI, certificates and trust.

*Last updated: 2026-12-06*

## What is PKI?

PKI is a framework of technologies, policies, roles and processes used to create, distribute, validate and revoke digital certificates. It supports authentication, confidentiality and integrity in many systems.

## Public and private keys

Asymmetric cryptography uses a mathematically related key pair. The private key must remain protected. The public key can be distributed. A digital signature created with a private key can be verified using the corresponding public key.

## Certificate contents

A X.509 certificate can contain a subject, issuer, public key, serial number, validity period, extensions and a CA signature. Subject Alternative Name (SAN) is commonly used to identify DNS names and other identities.

## Trust chain

A certificate chain links an end-entity certificate through one or more intermediate CAs to a trusted root CA. Trust depends on the relying system's trust configuration and successful validation.

## Revocation

Certificate revocation can be communicated through Certificate Revocation Lists (CRLs) and Online Certificate Status Protocol (OCSP). Revocation checking behaviour depends on the client and environment.

## Assignment response notes

- Explain the purpose of a CA.
- Distinguish root and intermediate CAs.
- Explain the role of a certificate and private key.
- Describe certificate-chain validation.
- Explain why revocation matters.
- Add the exact answers required by the original class assignment here.

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
