# Aircrack-ng: Airmon-ng Workflow

> Wireless monitoring workflow notes for authorised lab environments.

*Last updated: 2026-12-06*

## Purpose

Airmon-ng is part of the Aircrack-ng suite and helps manage wireless interfaces for monitor-mode capture. Monitor mode allows a compatible adapter to capture wireless frames beyond ordinary traffic addressed to the local station.

## Authorisation and safety

Use only your own wireless equipment or a network for which you have explicit permission. Do not capture other people's communications. A dedicated USB wireless adapter may be required; support depends on chipset and driver.

## Workflow

1. Identify the wireless adapter.
2. Check driver and chipset compatibility.
3. Review current network-manager state.
4. Enable monitor mode in the isolated lab.
5. Confirm the interface name and mode.
6. Capture only the authorised test traffic.
7. Stop capture and restore normal interface mode.
8. Preserve and hash the resulting capture.

## Example commands

```bash
sudo airmon-ng
sudo airmon-ng check
sudo airmon-ng start wlan0
iw dev
sudo airmon-ng stop wlan0mon
``` 

Interface names may differ. Verify the actual interface before running commands.

## DFIR considerations

Wireless captures can contain management, control and data frames. Capture completeness depends on channel, adapter, driver, location and duration. Record these conditions because a capture that does not contain a frame does not prove that the frame was never transmitted.

## Lab record

- Adapter/chipset:
- Driver:
- Interface:
- Channel:
- Monitor interface:
- Capture filename:
- Capture start/end time:
- Hash:
- Observations and limitations:

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
