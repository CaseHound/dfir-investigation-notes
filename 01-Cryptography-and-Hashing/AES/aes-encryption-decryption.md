# AES Encryption and Decryption

> Practical and forensic notes on the Advanced Encryption Standard (AES).

*Last updated: 2026-12-06*

## How AES works

AES is a symmetric block cipher. The same secret key is used for encryption and decryption. AES operates on 128-bit blocks and supports 128-, 192- and 256-bit keys.

AES is not a complete secure-storage design by itself. A mode of operation and appropriate handling of nonces or initialization vectors are also required.

## Common modes

- **GCM:** authenticated encryption; provides confidentiality and integrity when used correctly.
- **CBC:** requires correct padding and a separate integrity mechanism.
- **CTR:** turns the block cipher into a stream-like construction; nonce reuse is dangerous.
- **ECB:** reveals patterns in repeated plaintext blocks and should generally be avoided.

## Practical workflow

1. Identify the encryption tool and version.
2. Record the algorithm, mode and key size.
3. Identify how the key and nonce/IV are supplied.
4. Encrypt a test file in a controlled lab.
5. Decrypt the resulting file.
6. Compare the original and decrypted file hashes.
7. Record errors and limitations.

## Example integrity check

```bash
sha256sum original.bin decrypted.bin
cmp original.bin decrypted.bin
```

## DFIR considerations

Encrypted files may be relevant evidence even when their contents cannot be accessed. Preserve the original encrypted object, record its metadata and hash it before analysis. Do not modify the original while attempting decryption.

## Lab observations

- Operating system:
- Tool and version:
- AES mode:
- Key size:
- Input file:
- Output file:
- Original SHA-256:
- Decrypted SHA-256:
- Did the hashes match?
- Errors or limitations:

---

## Documentation status

- [ ] Practical procedure completed and verified
- [ ] Personal observations added
- [ ] Screenshots or supporting evidence added where appropriate
- [ ] Commands and references checked

> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.
