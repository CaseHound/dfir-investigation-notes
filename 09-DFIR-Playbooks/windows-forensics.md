# DFIR Playbook: Windows Forensics

> A workflow for collecting and analysing Windows endpoint artefacts.

*Last updated: 2026-12-06*

## Preparation and preservation

Record hostname, user context, operating system build, timezone and system time. Follow the incident authority and organisational procedures. Consider volatile evidence before shutdown or reboot.

## Important artefact sources

- Windows Event Logs.
- Registry hives and transaction logs.
- Prefetch files, where enabled.
- Windows Defender and security logs.
- Scheduled tasks and services.
- PowerShell logs.
- Browser artefacts.
- Amcache and application compatibility artefacts.
- NTFS metadata, including the MFT and USN Journal.

## Useful commands

```powershell
hostname
Get-Date
systeminfo
Get-NetTCPConnection
Get-Process
Get-Service
Get-ScheduledTask
Get-WinEvent -ListLog *
```

## Event investigation

Review Security, System, Application, PowerShell and relevant Defender logs. Commonly investigated Security events include 4624 (successful logon), 4625 (failed logon), 4688 (process creation when enabled), 4697 (service installation in relevant audit contexts) and 1102 (audit log cleared). Validate event meaning and availability against the Windows version and audit configuration.

## Timeline analysis

Normalise timestamps to a documented timezone. Correlate file timestamps, event logs, process activity, network connections and user actions. Consider time skew, timestamp manipulation and gaps in logging.

## Findings record

- Hostname:
- OS build:
- Timezone:
- User/account:
- Relevant artefacts:
- Event IDs:
- Timeline:
- Suspicious findings:
- Corroborating evidence:
- Limitations:

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
