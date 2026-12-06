# DFIR Playbook: Network Forensics

> A repeatable workflow for analysing network evidence during incident response.

*Last updated: 2026-12-06*

## Collection

Identify relevant capture points and log sources. Preserve PCAP files, firewall logs, DNS records, proxy logs, VPN records and network flow data. Record capture filters, time settings and collection limitations.

## Analysis

1. Hash and preserve source files.
2. Establish time range and timezone.
3. Identify hosts, addresses and protocols.
4. Review DNS queries and responses.
5. Examine unusual connection patterns.
6. Inspect relevant application-layer traffic.
7. Identify possible command-and-control or data transfer.
8. Correlate with endpoint and identity logs.

## Useful tools

```bash
capinfos capture.pcap
tshark -r capture.pcap
tshark -r capture.pcap -q -z conv,tcp
tcpdump -nn -r capture.pcap
```

## Interpretation

Account for NAT, proxies, VPNs, address reuse, clock drift and incomplete packet capture. An IP address does not automatically identify a person or device owner. Encrypted payloads may limit content inspection while leaving metadata available.

## Findings

- Capture source:
- PCAP hash:
- Time range/timezone:
- Relevant endpoints:
- Protocols:
- DNS findings:
- Suspicious connections:
- Correlated host evidence:
- Conclusion:
- Limitations:

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
