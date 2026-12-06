# PKI Fundamentals

> A technical reference for certificate-based trust and public key infrastructure.

*Last updated: 2026-12-06*

## PKI components

- Registration Authority (RA): validates identity information according to policy.
- Certificate Authority (CA): issues and signs certificates.
- Certificate repository: distributes certificates and related information.
- Relying party: validates and relies on a certificate.
- Revocation service: communicates certificate status.

## Certificate lifecycle

A typical lifecycle includes key generation, identity validation, certificate request, issuance, deployment, renewal and revocation or expiration. Private-key protection is essential throughout the lifecycle.

## Useful OpenSSL commands

Inspect a certificate:

```bash
openssl x509 -in certificate.crt -text -noout
```

Inspect a certificate request:

```bash
openssl req -in request.csr -text -noout
```

Inspect a certificate's dates:

```bash
openssl x509 -in certificate.crt -noout -dates
```

Verify a certificate against a CA file:

```bash
openssl verify -CAfile ca.crt certificate.crt
```

## DFIR investigation points

Collect the certificate, relevant chain certificates, configuration, logs and trust-store context. Record issuer, subject, serial number, validity, SAN values and signature algorithm. Consider whether a certificate was expired, revoked, misissued or trusted by the affected system.

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
