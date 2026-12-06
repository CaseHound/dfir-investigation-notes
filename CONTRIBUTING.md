# Contributing Guidelines

> Guidelines for maintaining consistent, accurate and reproducible technical documentation.

*Last updated: 2026-12-06*

## Writing standards

- Use clear technical English for reusable technical documentation.
- Explain acronyms on first use.
- Prefer concise headings and practical examples.
- Include tool names, versions and relevant operating systems.
- Use code blocks for commands and configuration.
- Never include passwords, private keys, personal information or real sensitive evidence.

## Evidence and accuracy

Never invent observations, command output, screenshots, hashes or conclusions. Clearly label theoretical examples as examples. Separate facts from hypotheses and document limitations.

When documenting a lab, record the date, environment, tool version, procedure, actual observations and any errors encountered.

## Suggested workflow

1. Create a branch for substantial changes.
2. Update the relevant Markdown document.
3. Check relative links and code formatting.
4. Verify commands in an appropriate test environment.
5. Review the diff before committing.
6. Use a descriptive commit message.

## Commit examples

```text
docs: add Wireshark handshake analysis
docs: improve PKI investigation notes
fix: correct evidence acquisition command
```

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
