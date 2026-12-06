# HxD: Hexadecimal Analysis

> Using a hexadecimal editor to inspect file contents and understand low-level data structures.

*Last updated: 2026-12-06*

## Hexadecimal representation

A hex editor displays raw bytes, usually as hexadecimal values alongside an ASCII representation. Each byte is represented by two hexadecimal digits. The displayed ASCII column is a convenience; not all bytes represent printable characters.

## Use cases

Hex analysis can help identify file signatures, inspect headers, locate embedded strings, compare binary files and investigate suspicious file structures. It should complement, not replace, higher-level forensic tools.

## Safe workflow

1. Create a working copy of the evidence file.
2. Hash the original and working copy.
3. Open the working copy in HxD.
4. Record the file size and offsets.
5. Inspect the header and relevant byte ranges.
6. Use search carefully and document offsets.
7. Do not save changes to the evidence copy.

## Common file signatures

| Format | Typical header bytes |
|---|---|
| PNG | `89 50 4E 47 0D 0A 1A 0A` |
| JPEG | `FF D8 FF` |
| PDF | `25 50 44 46` |
| ZIP | `50 4B 03 04` |
| GIF | `47 49 46 38` |

## DFIR considerations

File signatures can be spoofed or altered. A matching header is an indicator, not conclusive proof of file type. Consider internal structure, file extension, metadata and parser validation. Record the exact offset and bytes supporting each finding.

## Analysis record

- File name:
- Original SHA-256:
- File size:
- HxD version:
- Header bytes:
- Relevant offsets:
- ASCII strings:
- Interpretation:
- Limitations:

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
