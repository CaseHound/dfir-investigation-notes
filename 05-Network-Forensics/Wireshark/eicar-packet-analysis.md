# Wireshark: EICAR Packet Analysis

> A safe, controlled exercise for identifying the EICAR antivirus test string in network traffic.

*Last updated: 2026-12-06*

## EICAR test file

The EICAR test string is a standard, harmless test pattern used to verify antivirus detection. It is not malware, but security products may flag it as a test detection. Use it only in a controlled lab and follow institutional policy.

## Analysis objective

Determine whether a packet capture contains traffic associated with the test string, identify the relevant protocol and endpoints, and document what the capture can and cannot prove.

## Wireshark workflow

1. Open a copy of the PCAP.
2. Record file size and SHA-256.
3. Review capture metadata and time range.
4. Identify likely HTTP or other relevant streams.
5. Use protocol filters to narrow the traffic.
6. Follow the relevant stream where supported.
7. Search for the EICAR test string in decoded content.
8. Record packet numbers and stream details.

## Useful display filters

```text
http
tcp
dns
ip.addr == 192.0.2.10
http contains "EICAR"
``` 

Filter support depends on protocol decoding and Wireshark version.

## Interpretation

Finding the test string in a capture supports the conclusion that the string was present in the captured traffic. It does not by itself prove that a file was executed, that a host was compromised or that an antivirus product successfully detected it.

## Evidence record

- PCAP filename:
- SHA-256:
- Wireshark version:
- Relevant packet numbers:
- Source/destination:
- Protocol:
- Stream identifier:
- Observed content:
- Conclusion:
- Limitations:

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
