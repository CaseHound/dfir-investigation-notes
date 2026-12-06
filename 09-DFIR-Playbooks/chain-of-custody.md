# DFIR Playbook: Chain of Custody

> A repeatable process for documenting the possession and handling of digital evidence.

*Last updated: 2026-12-06*

## Purpose

Chain of custody documents who collected, accessed, transferred, stored or otherwise handled evidence. It supports accountability and helps demonstrate that evidence was controlled throughout the investigation.

## Required information

Record a unique evidence ID, description, source, collector, date/time with timezone, location, condition, packaging or storage details, hashes and every transfer or access event.

## Procedure

1. Assign a unique evidence identifier.
2. Photograph or document the evidence condition.
3. Record source and collection context.
4. Calculate hashes where applicable.
5. Package and secure the evidence.
6. Log every transfer and access.
7. Restrict access to authorised personnel.
8. Preserve the log with the case record.

## Important principles

Do not backdate entries or silently alter previous records. Correct mistakes using a traceable amendment. Use consistent timezones and identify the person making each entry.

## Related template

Use `10-Templates/evidence-log-template.md` to record evidence handling.

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
