# FTK Imager 4.7.1

> Tool documentation for AccessData FTK Imager and its use in forensic acquisition.

*Last updated: 2026-12-06*

## Purpose

FTK Imager is a forensic utility used to preview data and create forensic images of supported digital evidence sources. It can also calculate hashes and help inspect filesystems without treating the source as an ordinary working drive.

## Acquisition planning

Before acquisition, identify the evidence source, device identifier, capacity, connection method and any write-protection measures. Record who authorised the acquisition and the date/time. Use a validated write blocker where appropriate for physical media.

## Typical workflow

1. Launch the verified FTK Imager version.
2. Confirm the source device carefully.
3. Select the appropriate image type and destination.
4. Configure evidence identifiers and case metadata.
5. Enable verification options where available.
6. Complete acquisition.
7. Review acquisition and verification logs.
8. Record hashes and preserve the image and logs.

## Evidence formats

Common forensic image formats include raw/dd and E01. E01 can store metadata and support compression and segmentation. Choose a format that meets the case requirements and document the choice.

## Integrity

Compare acquisition hashes and verification results. Store the original evidence separately from working copies. A matching hash supports integrity verification but does not independently prove that the acquisition process was complete or that the source was authentic.

## Acquisition record

- FTK Imager version:
- Examiner:
- Case/reference:
- Source device:
- Source serial number:
- Write blocker:
- Image format:
- Destination:
- Start/end time:
- Hash algorithm and value:
- Verification result:
- Log filename:
- Issues:

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
