
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parent

# Each document gets its own subject-specific content.
# Lab observations and results are deliberately left for you to complete.

DOCS = {
    "README.md": {
        "title": "DFIR and Cybersecurity Portfolio",
        "intro": "A structured portfolio of cybersecurity coursework, digital forensics investigations, practical labs and incident response procedures.",
        "sections": [
            ("Portfolio objectives", """This repository documents the development of practical skills relevant to Digital Forensics and Incident Response (DFIR).

The focus is not only on understanding security technologies, but also on learning how to investigate incidents, preserve digital evidence, validate findings and communicate conclusions clearly."""),
            ("Core areas", """- Cryptography, hashing and password security
- Public Key Infrastructure (PKI), certificates and TLS
- Authentication, Kerberos and identity security
- Web application security
- Network and wireless forensics
- Digital forensic tools and evidence acquisition
- Linux forensic lab environments
- Incident response and forensic reporting"""),
            ("Evidence-handling principles", """All investigations should preserve the original evidence wherever possible. Work from forensic copies, calculate cryptographic hashes, document every action and maintain a clear chain of custody.

Never claim that an experiment succeeded unless the result was actually observed and recorded."""),
            ("Repository structure", """| Directory | Purpose |
|---|---|
| `01-Cryptography-and-Hashing` | Encryption, hashing and password security |
| `02-PKI-and-Network-Security` | Certificates, PKI and TLS |
| `03-Authentication-and-Identity` | Kerberos and identity investigations |
| `04-Web-Security` | Web security exercises |
| `05-Network-Forensics` | PCAP, Wi-Fi and network analysis |
| `06-Digital-Forensics-Tools` | Forensic software and hex analysis |
| `07-Linux-and-Forensic-Lab` | Lab environment documentation |
| `08-Evaluations` | Course evaluation notes |
| `09-DFIR-Playbooks` | Repeatable investigation procedures |
| `10-Templates` | Reusable case documentation templates |"""),
            ("Documentation standard", """Each practical report should distinguish between:
- **Theory:** what the technology or technique is intended to do.
- **Procedure:** the steps performed.
- **Observation:** what was actually seen.
- **Interpretation:** what the observation may mean.
- **Limitations:** what cannot be concluded from the available evidence."""),
        ],
    },
    "INDEX.md": {
        "title": "Portfolio Index",
        "intro": "Use this index to navigate the technical notes and DFIR procedures in this repository.",
        "sections": [
            ("Technical foundations", """- [Cryptography and Hashing](01-Cryptography-and-Hashing/README.md)
- [AES encryption and decryption](01-Cryptography-and-Hashing/AES/aes-encryption-decryption.md)
- [Password hashing and salting](01-Cryptography-and-Hashing/Password-Security/password-hashing-and-salting.md)
- [PKI and Network Security](02-PKI-and-Network-Security/README.md)
- [PKI Fundamentals](02-PKI-and-Network-Security/PKI/pki-fundamentals.md)
- [Windows Server 2025 PKI Lab](02-PKI-and-Network-Security/PKI/windows-server-2025-pki-lab.md)
- [TLS Lab](02-PKI-and-Network-Security/TLS/ftp-to-ftps-tls-lab.md)
- [Kerberos Investigation](03-Authentication-and-Identity/kerberos-investigation.md)
- [Web Security Exercises](04-Web-Security/portswigger-exercises.md)"""),
            ("Forensics and tools", """- [Network Forensics](05-Network-Forensics/README.md)
- [Wireless workflow](05-Network-Forensics/Wireless/airmon-ng-workflow.md)
- [Wi-Fi handshake analysis](05-Network-Forensics/Wireshark/wifi-handshake-analysis.md)
- [EICAR packet analysis](05-Network-Forensics/Wireshark/eicar-packet-analysis.md)
- [Digital Forensics Tools](06-Digital-Forensics-Tools/README.md)
- [FTK Imager](06-Digital-Forensics-Tools/FTK-Imager/ftk-imager-4.7.1.md)
- [HxD hex analysis](06-Digital-Forensics-Tools/Hex-Analysis/hxd-hex-analysis.md)
- [Kali Linux VM](07-Linux-and-Forensic-Lab/kali-linux-vm-installation.md)"""),
            ("Playbooks and templates", """- [Chain of Custody](09-DFIR-Playbooks/chain-of-custody.md)
- [Evidence Acquisition](09-DFIR-Playbooks/evidence-acquisition.md)
- [Incident Response Workflow](09-DFIR-Playbooks/incident-response-workflow.md)
- [Malware Triage](09-DFIR-Playbooks/malware-triage.md)
- [Network Forensics Playbook](09-DFIR-Playbooks/network-forensics.md)
- [Windows Forensics Playbook](09-DFIR-Playbooks/windows-forensics.md)
- [Case Notes Template](10-Templates/case-notes-template.md)
- [Evidence Log Template](10-Templates/evidence-log-template.md)
- [Forensic Report Template](10-Templates/forensic-report-template.md)
- [Tool Documentation Template](10-Templates/tool-documentation-template.md)"""),
        ],
    },
    "CONTRIBUTING.md": {
        "title": "Contributing Guidelines",
        "intro": "Guidelines for maintaining consistent, accurate and reproducible technical documentation.",
        "sections": [
            ("Writing standards", """- Use clear technical English for reusable technical documentation.
- Explain acronyms on first use.
- Prefer concise headings and practical examples.
- Include tool names, versions and relevant operating systems.
- Use code blocks for commands and configuration.
- Never include passwords, private keys, personal information or real sensitive evidence."""),
            ("Evidence and accuracy", """Never invent observations, command output, screenshots, hashes or conclusions. Clearly label theoretical examples as examples. Separate facts from hypotheses and document limitations.

When documenting a lab, record the date, environment, tool version, procedure, actual observations and any errors encountered."""),
            ("Suggested workflow", """1. Create a branch for substantial changes.
2. Update the relevant Markdown document.
3. Check relative links and code formatting.
4. Verify commands in an appropriate test environment.
5. Review the diff before committing.
6. Use a descriptive commit message."""),
            ("Commit examples", """```text
docs: add Wireshark handshake analysis
docs: improve PKI investigation notes
fix: correct evidence acquisition command
```"""),
        ],
    },
    "01-Cryptography-and-Hashing/README.md": {
        "title": "Cryptography and Hashing",
        "intro": "Notes on encryption, cryptographic hashes, password storage and integrity verification.",
        "sections": [
            ("Core concepts", """Encryption protects confidentiality by transforming readable data into ciphertext. Hashing produces a fixed-length digest used for integrity checking. These are different operations and should not be confused.

A digital signature uses asymmetric cryptography to support authenticity and integrity. A password hash is designed for secure password verification, not general file encryption."""),
            ("DFIR relevance", """Hashes help identify files, verify forensic copies and compare evidence across collection and analysis. Encryption may protect evidence, but it can also prevent investigators from accessing relevant data. Record the algorithm and the exact object that was hashed."""),
            ("Related notes", """See the AES and password security documents in this directory."""),
        ],
    },
    "01-Cryptography-and-Hashing/AES/aes-encryption-decryption.md": {
        "title": "AES Encryption and Decryption",
        "intro": "Practical and forensic notes on the Advanced Encryption Standard (AES).",
        "sections": [
            ("How AES works", """AES is a symmetric block cipher. The same secret key is used for encryption and decryption. AES operates on 128-bit blocks and supports 128-, 192- and 256-bit keys.

AES is not a complete secure-storage design by itself. A mode of operation and appropriate handling of nonces or initialization vectors are also required."""),
            ("Common modes", """- **GCM:** authenticated encryption; provides confidentiality and integrity when used correctly.
- **CBC:** requires correct padding and a separate integrity mechanism.
- **CTR:** turns the block cipher into a stream-like construction; nonce reuse is dangerous.
- **ECB:** reveals patterns in repeated plaintext blocks and should generally be avoided."""),
            ("Practical workflow", """1. Identify the encryption tool and version.
2. Record the algorithm, mode and key size.
3. Identify how the key and nonce/IV are supplied.
4. Encrypt a test file in a controlled lab.
5. Decrypt the resulting file.
6. Compare the original and decrypted file hashes.
7. Record errors and limitations."""),
            ("Example integrity check", """```bash
sha256sum original.bin decrypted.bin
cmp original.bin decrypted.bin
```"""),
            ("DFIR considerations", """Encrypted files may be relevant evidence even when their contents cannot be accessed. Preserve the original encrypted object, record its metadata and hash it before analysis. Do not modify the original while attempting decryption."""),
            ("Lab observations", """- Operating system:
- Tool and version:
- AES mode:
- Key size:
- Input file:
- Output file:
- Original SHA-256:
- Decrypted SHA-256:
- Did the hashes match?
- Errors or limitations:"""),
        ],
    },
    "01-Cryptography-and-Hashing/Password-Security/password-hashing-and-salting.md": {
        "title": "Password Hashing and Salting",
        "intro": "How passwords should be stored and how password-related evidence can be interpreted.",
        "sections": [
            ("Hashing versus encryption", """Password storage should normally use a dedicated password-hashing function rather than reversible encryption. A password verifier stores a derived value and parameters, not the original password.

General-purpose hashes such as MD5 and SHA-1 are unsuitable for password storage because they are too fast and have known weaknesses for this purpose."""),
            ("Salts", """A salt is a unique random value associated with a password hash. It prevents identical passwords from automatically producing identical stored values and makes precomputed rainbow-table attacks less useful.

A salt is not a secret. It is normally stored alongside the derived password hash."""),
            ("Recommended algorithms", """- Argon2id: modern memory-hard password hashing choice.
- scrypt: memory-hard password-based key derivation.
- bcrypt: established password hashing algorithm.
- PBKDF2: configurable iteration-based key derivation.

Use current security guidance and appropriate work factors for the deployment environment."""),
            ("Forensic relevance", """Password databases may contain usernames, salts, algorithm identifiers and derived hashes. Preserve the original database, record its hash and restrict access to extracted credentials. Do not publish recovered passwords or sensitive authentication material."""),
            ("Investigation checklist", """1. Identify the source and format of the password database.
2. Acquire a read-only copy where possible.
3. Calculate a cryptographic hash.
4. Identify the hashing algorithm and parameters.
5. Record whether salts are present.
6. Protect the extracted data.
7. Document the limits of any password assessment."""),
            ("Lab observations", """- Sample format:
- Hash algorithm:
- Salt present:
- Work factor/parameters:
- Tool used:
- Observations:
- Security limitations:"""),
        ],
    },
    "02-PKI-and-Network-Security/README.md": {
        "title": "PKI and Network Security",
        "intro": "Notes on certificates, trust relationships, certificate authorities and secure network communication.",
        "sections": [
            ("PKI overview", """Public Key Infrastructure (PKI) manages digital certificates and the public keys associated with identities. A Certificate Authority (CA) signs certificates to assert that a public key is associated with a particular identity or subject."""),
            ("Certificate validation", """A relying system should validate the certificate chain, validity period, intended usage, subject identity and revocation status where applicable. A certificate being present does not automatically mean that it is trusted."""),
            ("Network security relevance", """TLS uses certificates and cryptographic protocols to establish authenticated, encrypted connections. Incorrect certificate deployment, weak configurations and trust-store problems can expose systems to interception or service disruption."""),
            ("Related notes", """See the PKI fundamentals, Windows Server PKI and FTP-to-FTPS TLS documents."""),
        ],
    },
    "02-PKI-and-Network-Security/PKI/class-assignment-pki.md": {
        "title": "Class Assignment: Public Key Infrastructure",
        "intro": "Structured study notes for understanding PKI, certificates and trust.",
        "sections": [
            ("What is PKI?", """PKI is a framework of technologies, policies, roles and processes used to create, distribute, validate and revoke digital certificates. It supports authentication, confidentiality and integrity in many systems."""),
            ("Public and private keys", """Asymmetric cryptography uses a mathematically related key pair. The private key must remain protected. The public key can be distributed. A digital signature created with a private key can be verified using the corresponding public key."""),
            ("Certificate contents", """A X.509 certificate can contain a subject, issuer, public key, serial number, validity period, extensions and a CA signature. Subject Alternative Name (SAN) is commonly used to identify DNS names and other identities."""),
            ("Trust chain", """A certificate chain links an end-entity certificate through one or more intermediate CAs to a trusted root CA. Trust depends on the relying system's trust configuration and successful validation."""),
            ("Revocation", """Certificate revocation can be communicated through Certificate Revocation Lists (CRLs) and Online Certificate Status Protocol (OCSP). Revocation checking behaviour depends on the client and environment."""),
            ("Assignment response notes", """- Explain the purpose of a CA.
- Distinguish root and intermediate CAs.
- Explain the role of a certificate and private key.
- Describe certificate-chain validation.
- Explain why revocation matters.
- Add the exact answers required by the original class assignment here."""),
        ],
    },
    "02-PKI-and-Network-Security/PKI/pki-fundamentals.md": {
        "title": "PKI Fundamentals",
        "intro": "A technical reference for certificate-based trust and public key infrastructure.",
        "sections": [
            ("PKI components", """- Registration Authority (RA): validates identity information according to policy.
- Certificate Authority (CA): issues and signs certificates.
- Certificate repository: distributes certificates and related information.
- Relying party: validates and relies on a certificate.
- Revocation service: communicates certificate status."""),
            ("Certificate lifecycle", """A typical lifecycle includes key generation, identity validation, certificate request, issuance, deployment, renewal and revocation or expiration. Private-key protection is essential throughout the lifecycle."""),
            ("Useful OpenSSL commands", """Inspect a certificate:

```bash
openssl x509 -in certificate.crt -text -noout
```

Inspect a certificate request:

```bash
openssl req -in request.csr -text -noout
```

Inspect a certificate's dates:

```bash
openssl x509 -in certificate.crt -noout -dates
```

Verify a certificate against a CA file:

```bash
openssl verify -CAfile ca.crt certificate.crt
```"""),
            ("DFIR investigation points", """Collect the certificate, relevant chain certificates, configuration, logs and trust-store context. Record issuer, subject, serial number, validity, SAN values and signature algorithm. Consider whether a certificate was expired, revoked, misissued or trusted by the affected system."""),
        ],
    },
    "02-PKI-and-Network-Security/PKI/windows-server-2025-pki-lab.md": {
        "title": "Windows Server 2025 PKI Lab",
        "intro": "A lab guide for studying Active Directory Certificate Services and Windows certificate management.",
        "sections": [
            ("Lab objectives", """Understand the role of Active Directory Certificate Services (AD CS), certificate authorities, certificate templates and certificate enrolment. This document is a procedure guide; record your actual configuration and results separately."""),
            ("Preparation", """- Prepare an isolated lab network.
- Record Windows Server edition and build.
- Confirm hostname, IP configuration and DNS.
- Determine whether the server is domain-joined.
- Take a VM snapshot before major configuration changes.
- Use test identities and test certificates only."""),
            ("High-level workflow", """1. Plan the CA hierarchy and lab trust model.
2. Install the AD CS role using Server Manager or approved PowerShell procedures.
3. Configure the CA role service and CA type.
4. Review certificate templates.
5. Enrol a test certificate.
6. Inspect the issued certificate.
7. Validate trust from a test client.
8. Test renewal and revocation behaviour where supported.
9. Document and remove lab-only configuration when finished."""),
            ("Useful commands", """```powershell
Get-WindowsFeature ADCS*
certutil -config - -ping
certutil -store -user My
certutil -verify certificate.cer
```"""),
            ("Security considerations", """Protect CA private keys, restrict CA administration, audit certificate issuance and review certificate templates for excessive permissions or unsafe settings. AD CS misconfiguration can create serious identity and privilege-escalation risks."""),
            ("Lab record", """- Server version/build:
- CA type:
- CA common name:
- Domain/workgroup:
- Certificate template:
- Issued certificate subject:
- Serial number:
- Validity period:
- Client validation result:
- Screenshots/evidence:
- Problems encountered:"""),
        ],
    },
    "02-PKI-and-Network-Security/TLS/ftp-to-ftps-tls-lab.md": {
        "title": "FTP to FTPS: TLS Lab",
        "intro": "Study notes on protecting FTP communications with Transport Layer Security.",
        "sections": [
            ("FTP versus FTPS", """Traditional FTP does not provide encryption by default. Credentials and data may be exposed to network observers. FTPS adds TLS protection to FTP connections.

FTPS is not the same protocol as SFTP. SFTP operates over SSH, whereas FTPS is FTP protected by TLS."""),
            ("Explicit and implicit FTPS", """Explicit FTPS begins with an FTP connection and upgrades it to TLS using the AUTH TLS command. Implicit FTPS expects TLS immediately on connection. The modes use different connection behaviour and commonly different ports."""),
            ("Investigation workflow", """1. Identify the FTP server and client.
2. Record the configured FTPS mode.
3. Inspect the certificate presented by the server.
4. Capture traffic in an authorised lab.
5. Identify the TLS handshake.
6. Check whether application data is protected.
7. Review certificate validation and protocol configuration."""),
            ("Useful commands", """Inspect a TLS service where supported:

```bash
openssl s_client -connect server.example:21 -starttls ftp -showcerts
```

Capture traffic in an authorised lab:

```bash
sudo tcpdump -i eth0 -nn -s 0 -w ftps-lab.pcap
```"""),
            ("DFIR relevance", """A packet capture may reveal connection metadata, endpoints, timing and TLS negotiation details even when application payloads are encrypted. Do not assume that encryption makes all traffic metadata invisible."""),
            ("Lab observations", """- FTP server software/version:
- Client:
- FTPS mode:
- Certificate subject/issuer:
- TLS version:
- Cipher suite:
- Was certificate validation successful?
- PCAP filename and hash:
- Findings:"""),
        ],
    },
    "03-Authentication-and-Identity/kerberos-investigation.md": {
        "title": "Kerberos Investigation",
        "intro": "Independent technical reference for understanding and investigating Kerberos authentication in Windows environments.",
        "sections": [
            ("Scope and source limitation", """The original course assignment source was unavailable. This document is therefore an independent technical reference, not a reconstruction of the original assignment or its expected answers."""),
            ("Kerberos overview", """Kerberos is a network authentication protocol that uses tickets and a trusted Key Distribution Center (KDC). In an Active Directory environment, domain controllers commonly provide KDC services."""),
            ("Main components", """- Client: requests authentication.
- KDC: trusted authority that issues tickets.
- Authentication Service (AS): handles initial authentication.
- Ticket Granting Service (TGS): issues service tickets.
- Ticket Granting Ticket (TGT): allows a client to request service tickets.
- Service ticket: supports authentication to a particular service."""),
            ("Authentication flow", """At a high level, the client obtains a TGT through AS exchange, uses it to request a service ticket through TGS exchange, and presents the service ticket to the target service. Exact exchanges and encryption details depend on the environment and configuration."""),
            ("Windows event investigation", """Review relevant domain controller and endpoint security logs. Useful event IDs can include 4768 (TGT requested), 4769 (service ticket requested), 4771 (Kerberos pre-authentication failed) and 4776 (credential validation). Interpret events in context; event availability and fields vary by audit policy and Windows version."""),
            ("Investigation checklist", """1. Establish the affected account, host and time range.
2. Identify the domain controller handling authentication.
3. Review successful and failed authentication events.
4. Compare source addresses, target services and account activity.
5. Check clock synchronisation and ticket-related errors.
6. Correlate with endpoint, network and identity logs.
7. Record alternative explanations and limitations."""),
            ("Useful PowerShell commands", """```powershell
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4768,4769,4771}
klist
klist sessions
```"""),
            ("Findings to record", """- Domain:
- Account:
- Source host/IP:
- Target service:
- Relevant event IDs:
- Time range and timezone:
- Ticket-related observations:
- Correlated evidence:
- Conclusion and confidence:"""),
        ],
    },
    "04-Web-Security/portswigger-exercises.md": {
        "title": "PortSwigger Web Security Exercises",
        "intro": "A structured notebook for documenting authorised web application security labs.",
        "sections": [
            ("Scope and authorisation", """Only test applications that you own or for which you have explicit permission. PortSwigger Web Security Academy provides intentionally vulnerable training labs suitable for controlled learning."""),
            ("Core topics", """Common web vulnerability classes include SQL injection, cross-site scripting (XSS), cross-site request forgery (CSRF), authentication weaknesses, access-control flaws, path traversal, file upload vulnerabilities, server-side request forgery (SSRF) and insecure deserialisation."""),
            ("Methodology", """1. Read the lab objective and scope.
2. Identify the relevant request and response.
3. Form a hypothesis about the vulnerability.
4. Change one variable at a time.
5. Observe the server response.
6. Confirm the impact using the lab's intended success condition.
7. Record remediation and limitations."""),
            ("Evidence to capture", """Record the lab name, date, objective, affected endpoint, request method, relevant parameters, response behaviour and the evidence that supports the conclusion. Remove session cookies, tokens and other secrets before publishing notes."""),
            ("Defensive lessons", """Use parameterised queries, context-aware output encoding, server-side authorisation checks, CSRF protections, secure session management, safe file handling and strict input validation. Security controls should be applied at the appropriate trust boundary."""),
            ("Exercise log", """| Lab | Vulnerability | Observation | Remediation |
|---|---|---|---|
| To complete | To complete | To complete | To complete |"""),
        ],
    },
    "05-Network-Forensics/README.md": {
        "title": "Network Forensics",
        "intro": "Methods for collecting, preserving and analysing network evidence.",
        "sections": [
            ("Purpose", """Network forensics examines network communications to understand activity, identify suspicious behaviour and support incident investigations. Evidence may include PCAP files, firewall logs, DNS logs, proxy logs, flow records and wireless captures."""),
            ("Evidence preservation", """Preserve original captures, record acquisition details and calculate hashes. Document capture interface, filters, time settings, packet loss indicators and any collection limitations."""),
            ("Analysis workflow", """1. Validate the evidence file and hash.
2. Establish the time range and capture context.
3. Identify communicating hosts and protocols.
4. Examine DNS, TCP/UDP and application-layer activity.
5. Investigate anomalies and suspicious sequences.
6. Correlate with endpoint and server evidence.
7. Record conclusions and limitations."""),
            ("Tools", """Wireshark and tshark support packet inspection. tcpdump supports command-line capture. Zeek can generate structured network metadata. Tool selection should match the evidence type and investigation question."""),
        ],
    },
    "05-Network-Forensics/Wireless/airmon-ng-workflow.md": {
        "title": "Aircrack-ng: Airmon-ng Workflow",
        "intro": "Wireless monitoring workflow notes for authorised lab environments.",
        "sections": [
            ("Purpose", """Airmon-ng is part of the Aircrack-ng suite and helps manage wireless interfaces for monitor-mode capture. Monitor mode allows a compatible adapter to capture wireless frames beyond ordinary traffic addressed to the local station."""),
            ("Authorisation and safety", """Use only your own wireless equipment or a network for which you have explicit permission. Do not capture other people's communications. A dedicated USB wireless adapter may be required; support depends on chipset and driver."""),
            ("Workflow", """1. Identify the wireless adapter.
2. Check driver and chipset compatibility.
3. Review current network-manager state.
4. Enable monitor mode in the isolated lab.
5. Confirm the interface name and mode.
6. Capture only the authorised test traffic.
7. Stop capture and restore normal interface mode.
8. Preserve and hash the resulting capture."""),
            ("Example commands", """```bash
sudo airmon-ng
sudo airmon-ng check
sudo airmon-ng start wlan0
iw dev
sudo airmon-ng stop wlan0mon
``` 

Interface names may differ. Verify the actual interface before running commands."""),
            ("DFIR considerations", """Wireless captures can contain management, control and data frames. Capture completeness depends on channel, adapter, driver, location and duration. Record these conditions because a capture that does not contain a frame does not prove that the frame was never transmitted."""),
            ("Lab record", """- Adapter/chipset:
- Driver:
- Interface:
- Channel:
- Monitor interface:
- Capture filename:
- Capture start/end time:
- Hash:
- Observations and limitations:"""),
        ],
    },
    "05-Network-Forensics/Wireshark/eicar-packet-analysis.md": {
        "title": "Wireshark: EICAR Packet Analysis",
        "intro": "A safe, controlled exercise for identifying the EICAR antivirus test string in network traffic.",
        "sections": [
            ("EICAR test file", """The EICAR test string is a standard, harmless test pattern used to verify antivirus detection. It is not malware, but security products may flag it as a test detection. Use it only in a controlled lab and follow institutional policy."""),
            ("Analysis objective", """Determine whether a packet capture contains traffic associated with the test string, identify the relevant protocol and endpoints, and document what the capture can and cannot prove."""),
            ("Wireshark workflow", """1. Open a copy of the PCAP.
2. Record file size and SHA-256.
3. Review capture metadata and time range.
4. Identify likely HTTP or other relevant streams.
5. Use protocol filters to narrow the traffic.
6. Follow the relevant stream where supported.
7. Search for the EICAR test string in decoded content.
8. Record packet numbers and stream details."""),
            ("Useful display filters", """```text
http
tcp
dns
ip.addr == 192.0.2.10
http contains "EICAR"
``` 

Filter support depends on protocol decoding and Wireshark version."""),
            ("Interpretation", """Finding the test string in a capture supports the conclusion that the string was present in the captured traffic. It does not by itself prove that a file was executed, that a host was compromised or that an antivirus product successfully detected it."""),
            ("Evidence record", """- PCAP filename:
- SHA-256:
- Wireshark version:
- Relevant packet numbers:
- Source/destination:
- Protocol:
- Stream identifier:
- Observed content:
- Conclusion:
- Limitations:"""),
        ],
    },
    "05-Network-Forensics/Wireshark/wifi-handshake-analysis.md": {
        "title": "Wi-Fi Handshake Analysis",
        "intro": "Notes for examining wireless authentication exchanges in an authorised test capture.",
        "sections": [
            ("Background", """WPA2-Personal commonly uses a four-way handshake to establish session keys after a client and access point have authenticated using the configured pre-shared key. The handshake helps establish that both parties possess the required key material without transmitting the passphrase directly."""),
            ("Capture requirements", """A useful capture depends on adapter support, channel selection, capture duration and whether the relevant handshake frames were observed. A partial capture may be insufficient for analysis."""),
            ("Wireshark analysis", """1. Preserve and hash the original capture.
2. Open it in Wireshark.
3. Filter for EAPOL frames.
4. Identify the client and access point MAC addresses.
5. Examine the message sequence.
6. Determine whether the capture contains the required handshake messages.
7. Record packet numbers and any missing messages."""),
            ("Useful filter", """```text
eapol
wlan
wlan.fc.type_subtype == 0x08
```"""),
            ("DFIR interpretation", """A captured handshake is evidence of a wireless key-establishment exchange, not proof that a device was compromised. MAC addresses can be randomised or spoofed, and a capture may not identify a physical person. Correlate with access point logs, DHCP records and endpoint evidence."""),
            ("Lab record", """- Capture filename/hash:
- Access point MAC:
- Client MAC:
- SSID, if visible:
- Security protocol:
- EAPOL frames observed:
- Handshake completeness:
- Capture channel:
- Limitations:"""),
        ],
    },
    "06-Digital-Forensics-Tools/README.md": {
        "title": "Digital Forensics Tools",
        "intro": "Documentation for tools used to acquire, inspect and analyse digital evidence.",
        "sections": [
            ("Forensic tool principles", """A forensic tool should be used in a way that preserves evidence integrity and supports reproducibility. Record the tool name, version, operating system, settings, input evidence and output files."""),
            ("Acquisition versus analysis", """Acquisition creates a forensic copy or image of evidence. Analysis examines the acquired data. Keep these stages distinct and avoid analysing the only original copy when a safe forensic copy can be created."""),
            ("Tool validation", """Where practical, validate important tool functions against known test data. Record unexpected behaviour, errors, unsupported formats and limitations. A tool's output is not automatically correct merely because the tool is widely used."""),
            ("Tools in this section", """- FTK Imager: forensic acquisition and evidence preview.
- HxD: hexadecimal inspection and byte-level analysis."""),
        ],
    },
    "06-Digital-Forensics-Tools/FTK-Imager/ftk-imager-4.7.1.md": {
        "title": "FTK Imager 4.7.1",
        "intro": "Tool documentation for AccessData FTK Imager and its use in forensic acquisition.",
        "sections": [
            ("Purpose", """FTK Imager is a forensic utility used to preview data and create forensic images of supported digital evidence sources. It can also calculate hashes and help inspect filesystems without treating the source as an ordinary working drive."""),
            ("Acquisition planning", """Before acquisition, identify the evidence source, device identifier, capacity, connection method and any write-protection measures. Record who authorised the acquisition and the date/time. Use a validated write blocker where appropriate for physical media."""),
            ("Typical workflow", """1. Launch the verified FTK Imager version.
2. Confirm the source device carefully.
3. Select the appropriate image type and destination.
4. Configure evidence identifiers and case metadata.
5. Enable verification options where available.
6. Complete acquisition.
7. Review acquisition and verification logs.
8. Record hashes and preserve the image and logs."""),
            ("Evidence formats", """Common forensic image formats include raw/dd and E01. E01 can store metadata and support compression and segmentation. Choose a format that meets the case requirements and document the choice."""),
            ("Integrity", """Compare acquisition hashes and verification results. Store the original evidence separately from working copies. A matching hash supports integrity verification but does not independently prove that the acquisition process was complete or that the source was authentic."""),
            ("Acquisition record", """- FTK Imager version:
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
- Issues:"""),
        ],
    },
    "06-Digital-Forensics-Tools/Hex-Analysis/hxd-hex-analysis.md": {
        "title": "HxD: Hexadecimal Analysis",
        "intro": "Using a hexadecimal editor to inspect file contents and understand low-level data structures.",
        "sections": [
            ("Hexadecimal representation", """A hex editor displays raw bytes, usually as hexadecimal values alongside an ASCII representation. Each byte is represented by two hexadecimal digits. The displayed ASCII column is a convenience; not all bytes represent printable characters."""),
            ("Use cases", """Hex analysis can help identify file signatures, inspect headers, locate embedded strings, compare binary files and investigate suspicious file structures. It should complement, not replace, higher-level forensic tools."""),
            ("Safe workflow", """1. Create a working copy of the evidence file.
2. Hash the original and working copy.
3. Open the working copy in HxD.
4. Record the file size and offsets.
5. Inspect the header and relevant byte ranges.
6. Use search carefully and document offsets.
7. Do not save changes to the evidence copy."""),
            ("Common file signatures", """| Format | Typical header bytes |
|---|---|
| PNG | `89 50 4E 47 0D 0A 1A 0A` |
| JPEG | `FF D8 FF` |
| PDF | `25 50 44 46` |
| ZIP | `50 4B 03 04` |
| GIF | `47 49 46 38` |"""),
            ("DFIR considerations", """File signatures can be spoofed or altered. A matching header is an indicator, not conclusive proof of file type. Consider internal structure, file extension, metadata and parser validation. Record the exact offset and bytes supporting each finding."""),
            ("Analysis record", """- File name:
- Original SHA-256:
- File size:
- HxD version:
- Header bytes:
- Relevant offsets:
- ASCII strings:
- Interpretation:
- Limitations:"""),
        ],
    },
    "07-Linux-and-Forensic-Lab/kali-linux-vm-installation.md": {
        "title": "Kali Linux Virtual Machine Installation",
        "intro": "Lab notes for deploying a Kali Linux virtual machine for authorised cybersecurity and forensic exercises.",
        "sections": [
            ("Purpose", """A virtual machine provides an isolated and repeatable environment for security training. Kali Linux includes tools for penetration testing, network analysis and security research. Use these tools only in authorised environments."""),
            ("Preparation", """- Obtain the installer or prebuilt image from the official Kali distribution.
- Verify its checksum or signature using the official instructions.
- Select a supported hypervisor.
- Allocate appropriate CPU, memory and disk resources.
- Use an isolated or host-only network for risky lab exercises."""),
            ("Installation workflow", """1. Create a new virtual machine.
2. Attach the verified installation media.
3. Configure CPU, RAM and virtual disk.
4. Select the appropriate network mode.
5. Install the operating system.
6. Configure a non-default user and strong password.
7. Install updates.
8. Take a clean snapshot.
9. Document the VM configuration."""),
            ("Useful commands", """```bash
cat /etc/os-release
uname -a
ip address
ip route
df -h
free -h
sudo apt update
sudo apt full-upgrade
```"""),
            ("Forensic lab hygiene", """Keep test evidence separate from personal files. Take snapshots before experiments. Record changes to the VM and avoid connecting an intentionally vulnerable lab to untrusted networks. Ensure host-shared folders do not expose sensitive files."""),
            ("Environment record", """- Hypervisor/version:
- Kali version:
- VM CPU/RAM:
- Disk size:
- Network mode:
- IP address:
- Snapshot name/date:
- Tools installed:
- Issues:"""),
        ],
    },
    "08-Evaluations/evaluation-01.md": {
        "title": "Evaluation 01",
        "intro": "Study and revision notes for the first cybersecurity evaluation.",
        "sections": [
            ("Study scope", """Use this page to organise the topics covered by Evaluation 01. Confirm the actual syllabus and assessment requirements with the course material."""),
            ("Revision checklist", """- [ ] Explain confidentiality, integrity and availability.
- [ ] Distinguish encryption from hashing.
- [ ] Explain symmetric and asymmetric cryptography.
- [ ] Explain password hashing and salting.
- [ ] Describe certificate and CA roles.
- [ ] Explain basic PKI trust validation.
- [ ] Review the practical exercises relevant to the assessment."""),
            ("Knowledge gaps", """Record topics that need further revision, including the question, your current understanding and the source used to verify the answer."""),
            ("Personal revision notes", """- Assessment date:
- Topics covered:
- Topics requiring more study:
- Practice questions:
- Corrections after assessment:
- Lessons learned:"""),
        ],
    },
    "08-Evaluations/evaluation-02.md": {
        "title": "Evaluation 02",
        "intro": "Study and revision notes for the second cybersecurity evaluation.",
        "sections": [
            ("Study scope", """Use this page to organise the topics covered by Evaluation 02. Confirm the actual syllabus and assessment requirements with the course material."""),
            ("Revision checklist", """- [ ] Explain TLS and certificate validation.
- [ ] Understand authentication and Kerberos concepts.
- [ ] Interpret basic network traffic in Wireshark.
- [ ] Explain wireless security and handshake concepts.
- [ ] Describe forensic imaging and hash verification.
- [ ] Explain chain of custody and evidence integrity.
- [ ] Review relevant practical labs and tool workflows."""),
            ("Knowledge gaps", """Record uncertain topics and verify them against course material, vendor documentation and trusted technical references."""),
            ("Personal revision notes", """- Assessment date:
- Topics covered:
- Topics requiring more study:
- Practice questions:
- Corrections after assessment:
- Lessons learned:"""),
        ],
    },
    "09-DFIR-Playbooks/chain-of-custody.md": {
        "title": "DFIR Playbook: Chain of Custody",
        "intro": "A repeatable process for documenting the possession and handling of digital evidence.",
        "sections": [
            ("Purpose", """Chain of custody documents who collected, accessed, transferred, stored or otherwise handled evidence. It supports accountability and helps demonstrate that evidence was controlled throughout the investigation."""),
            ("Required information", """Record a unique evidence ID, description, source, collector, date/time with timezone, location, condition, packaging or storage details, hashes and every transfer or access event."""),
            ("Procedure", """1. Assign a unique evidence identifier.
2. Photograph or document the evidence condition.
3. Record source and collection context.
4. Calculate hashes where applicable.
5. Package and secure the evidence.
6. Log every transfer and access.
7. Restrict access to authorised personnel.
8. Preserve the log with the case record."""),
            ("Important principles", """Do not backdate entries or silently alter previous records. Correct mistakes using a traceable amendment. Use consistent timezones and identify the person making each entry."""),
            ("Related template", """Use `10-Templates/evidence-log-template.md` to record evidence handling."""),
        ],
    },
    "09-DFIR-Playbooks/evidence-acquisition.md": {
        "title": "DFIR Playbook: Evidence Acquisition",
        "intro": "A general procedure for planning and acquiring digital evidence while protecting integrity.",
        "sections": [
            ("Planning", """Define the investigation authority, scope, source systems, evidence priorities, acquisition method and potential business impact. Consider volatility: RAM and live network state may be lost when a system is powered down."""),
            ("Acquisition procedure", """1. Obtain authorisation.
2. Record system state and context.
3. Identify the evidence source precisely.
4. Select an appropriate acquisition method.
5. Use write protection where applicable.
6. Acquire the evidence.
7. Calculate cryptographic hashes.
8. Verify the acquisition where supported.
9. Secure the original and create a working copy.
10. Document tools, versions, settings and errors."""),
            ("Volatile evidence", """Depending on the case, volatile evidence may include memory, running processes, network connections and logged-in users. The decision to collect volatile data should consider the risk of altering the system and the applicable legal and organisational procedures."""),
            ("Quality checks", """Confirm that the image is readable, expected data is present, logs are retained and hashes are recorded. Document bad sectors, skipped files, access failures or other acquisition limitations."""),
            ("Acquisition record", """- Case ID:
- Authority:
- Source:
- Acquisition method:
- Tool/version:
- Start/end time:
- Hash algorithm/value:
- Verification:
- Storage location:
- Limitations:"""),
        ],
    },
    "09-DFIR-Playbooks/incident-response-workflow.md": {
        "title": "DFIR Playbook: Incident Response Workflow",
        "intro": "A structured approach to handling and investigating security incidents.",
        "sections": [
            ("1. Preparation", """Maintain response procedures, contact lists, logging, backups, access controls and forensic readiness. Ensure tools and evidence storage are available before an incident occurs."""),
            ("2. Identification", """Review alerts, user reports, endpoint telemetry, network logs and identity events. Establish whether the activity is suspicious and define the initial scope."""),
            ("3. Containment", """Limit further impact while preserving evidence where possible. Consider short-term and long-term containment. Record actions that change system state and obtain appropriate approvals."""),
            ("4. Eradication", """Identify and remove the root cause, such as malicious persistence, compromised credentials or vulnerable configurations. Preserve relevant artefacts before removal when feasible."""),
            ("5. Recovery", """Restore systems in a controlled manner, validate security controls and monitor for recurring activity. Confirm that business owners approve return to service."""),
            ("6. Lessons learned", """Document the timeline, impact, root cause, response decisions, evidence gaps and improvements. Update detection, prevention and response procedures."""),
            ("Investigation record", """- Incident ID:
- Detection source:
- Initial time:
- Affected assets/accounts:
- Scope:
- Containment actions:
- Evidence collected:
- Root cause:
- Recovery validation:
- Lessons learned:"""),
        ],
    },
    "09-DFIR-Playbooks/malware-triage.md": {
        "title": "DFIR Playbook: Malware Triage",
        "intro": "A safe first-response process for examining suspicious files and potential malware incidents.",
        "sections": [
            ("Safety first", """Do not execute suspicious files on a normal workstation. Use an isolated analysis environment with controlled networking and appropriate organisational approval. Treat unknown files as potentially harmful."""),
            ("Initial triage", """1. Record the source and acquisition context.
2. Preserve the original file.
3. Calculate SHA-256 and other required hashes.
4. Record file size, timestamps and metadata.
5. Identify file type using multiple indicators.
6. Review strings and static metadata using safe tools.
7. Check relevant endpoint and network telemetry.
8. Escalate to controlled analysis when necessary."""),
            ("Useful commands", """```bash
sha256sum suspicious-file
file suspicious-file
stat suspicious-file
strings -a suspicious-file | head
```"""),
            ("Indicators of compromise", """Potential indicators include file hashes, suspicious paths, process names, persistence entries, domains, IP addresses, registry changes and unusual network connections. An indicator must be evaluated in context; a single match may be benign or misleading."""),
            ("Do not overclaim", """A suspicious filename or antivirus detection does not alone prove execution or compromise. Correlate file evidence with process, event, memory and network artefacts."""),
            ("Triage record", """- Evidence ID:
- File name/type/size:
- SHA-256:
- Source:
- Detection:
- Metadata:
- Related processes:
- Network indicators:
- Static observations:
- Limitations:
- Escalation decision:"""),
        ],
    },
    "09-DFIR-Playbooks/network-forensics.md": {
        "title": "DFIR Playbook: Network Forensics",
        "intro": "A repeatable workflow for analysing network evidence during incident response.",
        "sections": [
            ("Collection", """Identify relevant capture points and log sources. Preserve PCAP files, firewall logs, DNS records, proxy logs, VPN records and network flow data. Record capture filters, time settings and collection limitations."""),
            ("Analysis", """1. Hash and preserve source files.
2. Establish time range and timezone.
3. Identify hosts, addresses and protocols.
4. Review DNS queries and responses.
5. Examine unusual connection patterns.
6. Inspect relevant application-layer traffic.
7. Identify possible command-and-control or data transfer.
8. Correlate with endpoint and identity logs."""),
            ("Useful tools", """```bash
capinfos capture.pcap
tshark -r capture.pcap
tshark -r capture.pcap -q -z conv,tcp
tcpdump -nn -r capture.pcap
```"""),
            ("Interpretation", """Account for NAT, proxies, VPNs, address reuse, clock drift and incomplete packet capture. An IP address does not automatically identify a person or device owner. Encrypted payloads may limit content inspection while leaving metadata available."""),
            ("Findings", """- Capture source:
- PCAP hash:
- Time range/timezone:
- Relevant endpoints:
- Protocols:
- DNS findings:
- Suspicious connections:
- Correlated host evidence:
- Conclusion:
- Limitations:"""),
        ],
    },
    "09-DFIR-Playbooks/windows-forensics.md": {
        "title": "DFIR Playbook: Windows Forensics",
        "intro": "A workflow for collecting and analysing Windows endpoint artefacts.",
        "sections": [
            ("Preparation and preservation", """Record hostname, user context, operating system build, timezone and system time. Follow the incident authority and organisational procedures. Consider volatile evidence before shutdown or reboot."""),
            ("Important artefact sources", """- Windows Event Logs.
- Registry hives and transaction logs.
- Prefetch files, where enabled.
- Windows Defender and security logs.
- Scheduled tasks and services.
- PowerShell logs.
- Browser artefacts.
- Amcache and application compatibility artefacts.
- NTFS metadata, including the MFT and USN Journal."""),
            ("Useful commands", """```powershell
hostname
Get-Date
systeminfo
Get-NetTCPConnection
Get-Process
Get-Service
Get-ScheduledTask
Get-WinEvent -ListLog *
```"""),
            ("Event investigation", """Review Security, System, Application, PowerShell and relevant Defender logs. Commonly investigated Security events include 4624 (successful logon), 4625 (failed logon), 4688 (process creation when enabled), 4697 (service installation in relevant audit contexts) and 1102 (audit log cleared). Validate event meaning and availability against the Windows version and audit configuration."""),
            ("Timeline analysis", """Normalise timestamps to a documented timezone. Correlate file timestamps, event logs, process activity, network connections and user actions. Consider time skew, timestamp manipulation and gaps in logging."""),
            ("Findings record", """- Hostname:
- OS build:
- Timezone:
- User/account:
- Relevant artefacts:
- Event IDs:
- Timeline:
- Suspicious findings:
- Corroborating evidence:
- Limitations:"""),
        ],
    },
    "10-Templates/case-notes-template.md": {
        "title": "Case Notes Template",
        "intro": "Reusable notes for documenting an investigation as it progresses.",
        "sections": [
            ("Case information", """- Case ID:
- Case name:
- Examiner:
- Date opened:
- Authority/scope:
- Timezone:"""),
            ("Investigation notes", """| Date/time | Action or observation | Evidence ID | Examiner |
|---|---|---|---|
| YYYY-MM-DD HH:MM TZ | | | |"""),
            ("Hypotheses and findings", """### Hypothesis
Describe the question being investigated.

### Supporting evidence
List evidence that supports the hypothesis.

### Contradicting evidence
List evidence that challenges the hypothesis.

### Assessment
Explain the current interpretation and confidence."""),
            ("Outstanding work", """- [ ] Additional evidence required
- [ ] Correlation required
- [ ] Validation required
- [ ] Report review required"""),
        ],
    },
    "10-Templates/evidence-log-template.md": {
        "title": "Evidence Log Template",
        "intro": "Reusable register for identifying and tracking digital evidence.",
        "sections": [
            ("Evidence register", """| Evidence ID | Description | Source | Collector | Date/time | SHA-256 | Storage location |
|---|---|---|---|---|---|---|
| E-001 | | | | | | |"""),
            ("Chain-of-custody entries", """| Date/time + timezone | Released by | Received by | Purpose | Location | Signatures/record |
|---|---|---|---|---|---|
| | | | | | |"""),
            ("Handling requirements", """Record packaging, write blockers, access restrictions, storage conditions and any change in evidence condition. Keep a traceable record of corrections and transfers."""),
        ],
    },
    "10-Templates/forensic-report-template.md": {
        "title": "Forensic Report Template",
        "intro": "A structured template for communicating forensic findings clearly and defensibly.",
        "sections": [
            ("1. Executive summary", """Summarise the investigation question, scope, major findings and overall conclusion in language suitable for the intended audience."""),
            ("2. Authority and scope", """Document who authorised the work, what systems or evidence were in scope and any exclusions."""),
            ("3. Evidence received", """List evidence identifiers, descriptions, sources, acquisition dates, hashes and condition on receipt."""),
            ("4. Methodology", """Describe tools, versions, procedures, settings and validation steps. Explain any deviations from standard procedures."""),
            ("5. Findings", """Present observations supported by evidence references. Separate direct observations from interpretation. Include relevant timestamps and timezone."""),
            ("6. Analysis and limitations", """Explain the significance of the findings, alternative explanations, missing evidence and technical limitations."""),
            ("7. Conclusion", """Answer the investigation questions within the limits of the evidence. Avoid claims that exceed what the evidence supports."""),
            ("8. Appendices", """Include evidence logs, hash lists, relevant screenshots, tool output and chain-of-custody records where appropriate."""),
        ],
    },
    "10-Templates/tool-documentation-template.md": {
        "title": "Tool Documentation Template",
        "intro": "A standard format for documenting forensic and security tools.",
        "sections": [
            ("Tool information", """- Tool name:
- Vendor/project:
- Version:
- Operating system:
- Official source:
- Date tested:"""),
            ("Purpose and capabilities", """Describe what the tool is designed to do, the evidence types it supports and its important features."""),
            ("Installation and configuration", """Document installation source, verification method, dependencies, configuration and any relevant security settings."""),
            ("Workflow", """1. Describe preparation.
2. Identify input evidence.
3. Record relevant settings.
4. Describe execution.
5. Explain output files.
6. Record verification steps."""),
            ("Validation and limitations", """Describe how the tool was tested, known limitations, unsupported formats, potential sources of error and any independent validation performed."""),
            ("DFIR relevance", """Explain when the tool is useful in an investigation and how its use affects evidence integrity, reproducibility and reporting."""),
        ],
    },
}

SPECIAL_FILES = {
    ".gitignore": """# Operating system
.DS_Store
Thumbs.db
Desktop.ini

# Editors and IDEs
.vscode/
.idea/
*.swp
*.swo

# Temporary and backup files
*.tmp
*.bak
*~

# Logs
*.log

# Sensitive material - never commit secrets
.env
.env.*
*.key
*.pem
*.p12
*.pfx
secrets/
credentials/

# Large forensic evidence should be stored separately
*.pcap
*.pcapng
*.E01
*.001
*.dd
*.raw
*.mem
*.dmp
""",
    "LICENSE": """MIT License

Copyright (c) 2026 Repository Owner

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
""",
}


def render_document(title, intro, sections):
    output = [
        f"# {title}",
        "",
        f"> {intro}",
        "",
        f"*Last updated: {date.today().isoformat()}*",
        "",
    ]

    for heading, body in sections:
        output.extend([f"## {heading}", "", body.strip(), ""])

    output.extend([
        "---",
        "",
        "## Documentation status",
        "",
        "- [ ] Practical procedure completed and verified",
        "- [ ] Personal observations added",
        "- [ ] Screenshots or supporting evidence added where appropriate",
        "- [ ] Commands and references checked",
        "",
        "> **Important:** This document is a technical study note. Add your own verified lab results before presenting it as evidence of completed practical work.",
        "",
    ])
    return "\n".join(output)


def main():
    written = []

    for relative_path, data in DOCS.items():
        path = ROOT / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        content = render_document(
            data["title"],
            data["intro"],
            data["sections"],
        )
        path.write_text(content, encoding="utf-8")
        written.append(relative_path)

    for relative_path, content in SPECIAL_FILES.items():
        path = ROOT / relative_path
        path.write_text(content.strip() + "\n", encoding="utf-8")
        written.append(relative_path)

    print(f"\nCompleted: {len(written)} files written.")
    print("Repository:", ROOT)
    print("\nFiles written:")
    for item in sorted(written):
        print(" -", item)

    print("\nNext checks:")
    print("  find . -type f -not -path './.git/*' -empty")
    print("  git status --short")
    print("  git diff --stat")


if __name__ == "__main__":
    main()
