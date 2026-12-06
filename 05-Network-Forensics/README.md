# Network Forensics

> Methods for collecting, preserving and analysing network evidence.

*Last updated: 2026-12-06*

## Purpose

Network forensics examines network communications to understand activity, identify suspicious behaviour and support incident investigations. Evidence may include PCAP files, firewall logs, DNS logs, proxy logs, flow records and wireless captures.

## Evidence preservation

Preserve original captures, record acquisition details and calculate hashes. Document capture interface, filters, time settings, packet loss indicators and any collection limitations.

## Analysis workflow

1. Validate the evidence file and hash.
2. Establish the time range and capture context.
3. Identify communicating hosts and protocols.
4. Examine DNS, TCP/UDP and application-layer activity.
5. Investigate anomalies and suspicious sequences.
6. Correlate with endpoint and server evidence.
7. Record conclusions and limitations.

## Tools

Wireshark and tshark support packet inspection. tcpdump supports command-line capture. Zeek can generate structured network metadata. Tool selection should match the evidence type and investigation question.

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
