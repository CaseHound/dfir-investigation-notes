# Kerberos Investigation

> Independent technical reference for understanding and investigating Kerberos authentication in Windows environments.

*Last updated: 2026-12-06*

## Scope and source limitation

The original course assignment source was unavailable. This document is therefore an independent technical reference, not a reconstruction of the original assignment or its expected answers.

## Kerberos overview

Kerberos is a network authentication protocol that uses tickets and a trusted Key Distribution Center (KDC). In an Active Directory environment, domain controllers commonly provide KDC services.

## Main components

- Client: requests authentication.
- KDC: trusted authority that issues tickets.
- Authentication Service (AS): handles initial authentication.
- Ticket Granting Service (TGS): issues service tickets.
- Ticket Granting Ticket (TGT): allows a client to request service tickets.
- Service ticket: supports authentication to a particular service.

## Authentication flow

At a high level, the client obtains a TGT through AS exchange, uses it to request a service ticket through TGS exchange, and presents the service ticket to the target service. Exact exchanges and encryption details depend on the environment and configuration.

## Windows event investigation

Review relevant domain controller and endpoint security logs. Useful event IDs can include 4768 (TGT requested), 4769 (service ticket requested), 4771 (Kerberos pre-authentication failed) and 4776 (credential validation). Interpret events in context; event availability and fields vary by audit policy and Windows version.

## Investigation checklist

1. Establish the affected account, host and time range.
2. Identify the domain controller handling authentication.
3. Review successful and failed authentication events.
4. Compare source addresses, target services and account activity.
5. Check clock synchronisation and ticket-related errors.
6. Correlate with endpoint, network and identity logs.
7. Record alternative explanations and limitations.

## Useful PowerShell commands

```powershell
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4768,4769,4771}
klist
klist sessions
```

## Findings to record

- Domain:
- Account:
- Source host/IP:
- Target service:
- Relevant event IDs:
- Time range and timezone:
- Ticket-related observations:
- Correlated evidence:
- Conclusion and confidence:

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
