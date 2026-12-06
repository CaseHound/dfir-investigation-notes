# Kali Linux Virtual Machine Installation

> Lab notes for deploying a Kali Linux virtual machine for authorised cybersecurity and forensic exercises.

*Last updated: 2026-12-06*

## Purpose

A virtual machine provides an isolated and repeatable environment for security training. Kali Linux includes tools for penetration testing, network analysis and security research. Use these tools only in authorised environments.

## Preparation

- Obtain the installer or prebuilt image from the official Kali distribution.
- Verify its checksum or signature using the official instructions.
- Select a supported hypervisor.
- Allocate appropriate CPU, memory and disk resources.
- Use an isolated or host-only network for risky lab exercises.

## Installation workflow

1. Create a new virtual machine.
2. Attach the verified installation media.
3. Configure CPU, RAM and virtual disk.
4. Select the appropriate network mode.
5. Install the operating system.
6. Configure a non-default user and strong password.
7. Install updates.
8. Take a clean snapshot.
9. Document the VM configuration.

## Useful commands

```bash
cat /etc/os-release
uname -a
ip address
ip route
df -h
free -h
sudo apt update
sudo apt full-upgrade
```

## Forensic lab hygiene

Keep test evidence separate from personal files. Take snapshots before experiments. Record changes to the VM and avoid connecting an intentionally vulnerable lab to untrusted networks. Ensure host-shared folders do not expose sensitive files.

## Environment record

- Hypervisor/version:
- Kali version:
- VM CPU/RAM:
- Disk size:
- Network mode:
- IP address:
- Snapshot name/date:
- Tools installed:
- Issues:

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
