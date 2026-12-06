# DFIR Playbook: Evidence Acquisition

> A general procedure for planning and acquiring digital evidence while protecting integrity.

*Last updated: 2026-12-06*

## Planning

Define the investigation authority, scope, source systems, evidence priorities, acquisition method and potential business impact. Consider volatility: RAM and live network state may be lost when a system is powered down.

## Acquisition procedure

1. Obtain authorisation.
2. Record system state and context.
3. Identify the evidence source precisely.
4. Select an appropriate acquisition method.
5. Use write protection where applicable.
6. Acquire the evidence.
7. Calculate cryptographic hashes.
8. Verify the acquisition where supported.
9. Secure the original and create a working copy.
10. Document tools, versions, settings and errors.

## Volatile evidence

Depending on the case, volatile evidence may include memory, running processes, network connections and logged-in users. The decision to collect volatile data should consider the risk of altering the system and the applicable legal and organisational procedures.

## Quality checks

Confirm that the image is readable, expected data is present, logs are retained and hashes are recorded. Document bad sectors, skipped files, access failures or other acquisition limitations.

## Acquisition record

- Case ID:
- Authority:
- Source:
- Acquisition method:
- Tool/version:
- Start/end time:
- Hash algorithm/value:
- Verification:
- Storage location:
- Limitations:

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
