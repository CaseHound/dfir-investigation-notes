# FTP to FTPS: TLS Lab

> Study notes on protecting FTP communications with Transport Layer Security.

*Last updated: 2026-12-06*

## FTP versus FTPS

Traditional FTP does not provide encryption by default. Credentials and data may be exposed to network observers. FTPS adds TLS protection to FTP connections.

FTPS is not the same protocol as SFTP. SFTP operates over SSH, whereas FTPS is FTP protected by TLS.

## Explicit and implicit FTPS

Explicit FTPS begins with an FTP connection and upgrades it to TLS using the AUTH TLS command. Implicit FTPS expects TLS immediately on connection. The modes use different connection behaviour and commonly different ports.

## Investigation workflow

1. Identify the FTP server and client.
2. Record the configured FTPS mode.
3. Inspect the certificate presented by the server.
4. Capture traffic in an authorised lab.
5. Identify the TLS handshake.
6. Check whether application data is protected.
7. Review certificate validation and protocol configuration.

## Useful commands

Inspect a TLS service where supported:

```bash
openssl s_client -connect server.example:21 -starttls ftp -showcerts
```

Capture traffic in an authorised lab:

```bash
sudo tcpdump -i eth0 -nn -s 0 -w ftps-lab.pcap
```

## DFIR relevance

A packet capture may reveal connection metadata, endpoints, timing and TLS negotiation details even when application payloads are encrypted. Do not assume that encryption makes all traffic metadata invisible.

## Lab observations

- FTP server software/version:
- Client:
- FTPS mode:
- Certificate subject/issuer:
- TLS version:
- Cipher suite:
- Was certificate validation successful?
- PCAP filename and hash:
- Findings:

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
