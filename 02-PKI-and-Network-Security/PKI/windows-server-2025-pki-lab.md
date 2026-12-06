# Windows Server 2025 PKI Lab

> A lab guide for studying Active Directory Certificate Services and Windows certificate management.

*Last updated: 2026-12-06*

## Lab objectives

Understand the role of Active Directory Certificate Services (AD CS), certificate authorities, certificate templates and certificate enrolment. This document is a procedure guide; record your actual configuration and results separately.

## Preparation

- Prepare an isolated lab network.
- Record Windows Server edition and build.
- Confirm hostname, IP configuration and DNS.
- Determine whether the server is domain-joined.
- Take a VM snapshot before major configuration changes.
- Use test identities and test certificates only.

## High-level workflow

1. Plan the CA hierarchy and lab trust model.
2. Install the AD CS role using Server Manager or approved PowerShell procedures.
3. Configure the CA role service and CA type.
4. Review certificate templates.
5. Enrol a test certificate.
6. Inspect the issued certificate.
7. Validate trust from a test client.
8. Test renewal and revocation behaviour where supported.
9. Document and remove lab-only configuration when finished.

## Useful commands

```powershell
Get-WindowsFeature ADCS*
certutil -config - -ping
certutil -store -user My
certutil -verify certificate.cer
```

## Security considerations

Protect CA private keys, restrict CA administration, audit certificate issuance and review certificate templates for excessive permissions or unsafe settings. AD CS misconfiguration can create serious identity and privilege-escalation risks.

## Lab record

- Server version/build:
- CA type:
- CA common name:
- Domain/workgroup:
- Certificate template:
- Issued certificate subject:
- Serial number:
- Validity period:
- Client validation result:
- Screenshots/evidence:
- Problems encountered:

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
