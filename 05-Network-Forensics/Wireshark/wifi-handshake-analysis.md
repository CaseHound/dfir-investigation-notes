# Wi-Fi Handshake Analysis

> Notes for examining wireless authentication exchanges in an authorised test capture.

*Last updated: 2026-12-06*

## Background

WPA2-Personal commonly uses a four-way handshake to establish session keys after a client and access point have authenticated using the configured pre-shared key. The handshake helps establish that both parties possess the required key material without transmitting the passphrase directly.

## Capture requirements

A useful capture depends on adapter support, channel selection, capture duration and whether the relevant handshake frames were observed. A partial capture may be insufficient for analysis.

## Wireshark analysis

1. Preserve and hash the original capture.
2. Open it in Wireshark.
3. Filter for EAPOL frames.
4. Identify the client and access point MAC addresses.
5. Examine the message sequence.
6. Determine whether the capture contains the required handshake messages.
7. Record packet numbers and any missing messages.

## Useful filter

```text
eapol
wlan
wlan.fc.type_subtype == 0x08
```

## DFIR interpretation

A captured handshake is evidence of a wireless key-establishment exchange, not proof that a device was compromised. MAC addresses can be randomised or spoofed, and a capture may not identify a physical person. Correlate with access point logs, DHCP records and endpoint evidence.

## Lab record

- Capture filename/hash:
- Access point MAC:
- Client MAC:
- SSID, if visible:
- Security protocol:
- EAPOL frames observed:
- Handshake completeness:
- Capture channel:
- Limitations:

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
