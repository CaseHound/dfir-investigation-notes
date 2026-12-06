# PKI and Network Security

> Notes on certificates, trust relationships, certificate authorities and secure network communication.

*Last updated: 2026-12-06*

## PKI overview

Public Key Infrastructure (PKI) manages digital certificates and the public keys associated with identities. A Certificate Authority (CA) signs certificates to assert that a public key is associated with a particular identity or subject.

## Certificate validation

A relying system should validate the certificate chain, validity period, intended usage, subject identity and revocation status where applicable. A certificate being present does not automatically mean that it is trusted.

## Network security relevance

TLS uses certificates and cryptographic protocols to establish authenticated, encrypted connections. Incorrect certificate deployment, weak configurations and trust-store problems can expose systems to interception or service disruption.

## Related notes

See the PKI fundamentals, Windows Server PKI and FTP-to-FTPS TLS documents.

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
