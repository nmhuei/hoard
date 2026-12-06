---
title: "APTV3R4_STRIKES_AGAIN — forensics"
date: "2026-05-30"
---

# APTV3R4\_STRIKES\_AGAIN · forensics · 705 pts

**Flag:** `grey{7r1v14l_70_f0ll0w_7h3_5mb3_7r41l}`

## Challenge

> Help! One of our club's computers was breached. Somehow the APT got hold of the
> keyfile needed to decrypt our secret flag, but they still couldn't find the
> encrypted file. Funny thing is, our flag vault keeps it open in the background.
> Can you help the APT finish the job?

Authors: **kestryix, hexerberg** · 1000 pts · 0 solves.

Handout: `artifact.pcap` (22 MB breach capture). Live service:
`challs.nusgreyhats.org:35667` ("Vera's Super Secret File Vaults").

## Recon

### The pcap (23,977 packets — mostly noise)

Protocol-hierarchy triage in tshark/Wireshark immediately shows the capture is
dominated by:

- **QUIC / TLS 1.3** — UDP-443 traffic to reddit.com, youtube.com, instagram.com
  (ordinary browser activity). All payload is encrypted.
- **OCSP** — certificate status checks. Noise.
- **DNS, SSDP, mDNS, NTP, DHCP** — local LAN housekeeping. Noise.
- **SMB2 / SMB3** — one session, destination `143.198.94.124:445`.
- **HTTP** (plaintext TCP) — one session, victim `192.168.73.130` to
  `35.187.240.51:35667` (Host: `challs.nusgreyhats.org`).

The two non-noise streams are SMB and HTTP. Start with HTTP because it is
immediately readable.

```
tshark -r artifact.pcap -Y 'http' -T fields \
  -e http.request.method -e http.request.full_uri
```

Output (condensed):

```
GET  http://challs.nusgreyhats.org:35667/
GET  http://challs.nusgreyhats.org:35667/assets/index-DtLtnjXE.js
GET  http://challs.nusgreyhats.org:35667/api/vault?upload=mem_dump.dmp&token=PV6QKm8XtToPXK4G4u9uatWRX9GQlERnawgC31Uj5qb8KypnHVzPpNusmb84GdDvJZq
GET  http://challs.nusgreyhats.org:35667/api/vault?download=test.txt&token=PV6QKm8XtToPXK4G4u9uatWRX9GQlERnawgC31Uj5qb8KypnHVzPpNusmb84GdDvJZq
```

Two immediate findings: (a) the 67-char vault access token is fully exposed in
the request URIs, and (b) the victim's browser "uploaded" a file called
`mem_dump.dmp` to the vault — despite the UI advertising upload as "UNDER
MAINTENANCE."

### The vault web application

The SPA's compiled JavaScript (`assets/index-DtLtnjXE.js`) documents the API:

```
GET /api/vault?download=<name>&token=<67-char-token>
GET /api/vault?upload=<name>&token=<67-char-token>
```

Download serves a file from the vault directory by **basename only** — path
components are stripped server-side, so traversal attempts (`../`, `/proc/self/fd/N`,
absolute paths) all return 404. Upload is a no-op: the server returns
`200 "upload successful"` for any filename but never creates a downloadable file.
This means `mem_dump.dmp` was **pre-staged** in the vault directory. It did not
arrive via the upload call visible in the pcap.

Key extracted from the pcap:

```
token = PV6QKm8XtToPXK4G4u9uatWRX9GQlERnawgC31Uj5qb8KypnHVzPpNusmb84GdDvJZq
```

(67 characters. This is the vault *access credential*, not a decryption key.)

## Vulnerability / Key Insight

This challenge stacks three independent forensic techniques, connected by a
storyline:

1. **Leaked API token from plaintext HTTP in a noisy pcap.** The browsing noise is
   a deliberate distraction; protocol-hierarchy triage focuses attention on the only
   plaintext session.

2. **Memory-image forensics: carving a deleted-but-open file.** The vault process
   fabricates 250 MB of random noise and 1,000 decoy records in memory, then holds
   the *real* encrypted flag open indefinitely with a `time.sleep(999999)` call.
   Downloading the memory dump gives access to the encrypted flag even though it was
   never written to disk as a named file. The `BEGIN_REAL_ARTIFACT` / `END_REAL_ARTIFACT`
   markers allow a targeted carve despite the sea of fake data.

3. **SMB3 encryption cracked via NetNTLMv2.** The access token is an authentication
   credential for the vault, not a decryption passphrase. The real decryption key was
   exfiltrated over a separate channel — an SMB3 (dialect 0x0311) session that is
   **transport-encrypted**. SMB3 encryption keys are derived from the user's NTLM
   password. Cracking the NetNTLMv2 handshake captured in the pcap yields the password,
   which Wireshark/tshark can use to re-derive the session keys and decrypt the entire
   SMB session.

The challenge's flag text ("trivial to follow the smb3 trail") and the SMB server
hostname (`TRIVIAL-TO-VERITY`) signal the intended path explicitly — in retrospect.
The APT actor's username `APT` and the workgroup `WORKGROUP` are similarly on-the-nose.
These clues only become legible once you have the SMB session decrypted.

## Exploitation

### Step 1 — Extract the vault access token (from the pcap)

Use tshark to extract HTTP URIs:

```bash
tshark -r artifact.pcap -Y 'http.request' \
  -T fields -e http.request.full_uri 2>/dev/null
```

The upload request URI contains the 67-char token in the clear. Record it:

```
PV6QKm8XtToPXK4G4u9uatWRX9GQlERnawgC31Uj5qb8KypnHVzPpNusmb84GdDvJZq
```

### Step 2 — Download the memory dump from the live vault

With the token, download `mem_dump.dmp` from the live service (2.3 GB zip,
unzips to a 4.9 GB raw memory image):

```bash
curl -o mem_dump.dmp \
  "http://challs.nusgreyhats.org:35667/api/vault?download=mem_dump.dmp&token=PV6QKm8XtToPXK4G4u9uatWRX9GQlERnawgC31Uj5qb8KypnHVzPpNusmb84GdDvJZq"
unzip mem_dump.dmp        # -> dump/mem_dump.dmp (4.9 GB raw image)
```

**Dead end — /proc traversal.** Before trying the memory dump we attempted
`download=/proc/self/fd/N` and various depth-prefixed variants
(`download=../../../../proc/self/fd/3` etc.). All return 404 — the server resolves
to basename only. The intended approach is the pre-staged memory dump.

**Dead end — token as decryption passphrase.** We also attempted to use the
67-char token directly as an OpenSSL passphrase (see Step 5), exhausting all
common cipher / KDF / digest combinations. Every attempt produces "bad decrypt" or
non-UTF-8 garbage. The token is purely an access credential.

### Step 3 — Understand the vault process and carve flag.enc

Reverse-engineering the memory image reveals the logic of `noisy_vault.py`:

```python
import os, time

# 250 MB of random noise (anti-carving)
junk = os.urandom(250 * 1024 * 1024)

# 1,000 decoy records — fake keys and fake flags
decoys = []
for i in range(1000):
    decoys.append({
        "keyfile": f"/tmp/keyfile_{i}.txt",
        "encfile": f"/opt/vault/flag_{i}.enc",
        "key":     f"FAKE_KEY_{''.join(f'{b:02x}' for b in os.urandom(32))}",
        "flag":    f"grey{{fake_flag_{i}}}",
    })

# The REAL encrypted flag — never written to disk, held open in memory
with open("flag.enc", "rb") as fh:
    flag_enc = fh.read()

buffers = []
buffers.append(
    b"BEGIN_REAL_ARTIFACT_flag.enc\n" + flag_enc + b"\nEND_REAL_ARTIFACT\n"
)

time.sleep(999999)   # "keeps it open in the background"
```

The dump contains 177,663 occurrences of `grey{` — all of them `grey{fake_flag_N}`
decoys. The real flag is present only in encrypted form. Searching for `grey{` is
a dead end; searching for the markers is not:

```bash
# Find the byte offset of the start marker
python3 - <<'EOF'
data = open("dump/mem_dump.dmp", "rb").read()
start_tag = b"BEGIN_REAL_ARTIFACT_flag.enc\n"
end_tag   = b"\nEND_REAL_ARTIFACT\n"
s = data.index(start_tag) + len(start_tag)
e = data.index(end_tag, s)
open("solve/flag.enc", "wb").write(data[s:e])
print(f"carved {e - s} bytes")
EOF
```

Output: `carved 64 bytes`. The 64-byte blob is an OpenSSL `Salted__` envelope:

```
bytes  0- 7: 53 61 6c 74 65 64 5f 5f  ("Salted__")
bytes  8-15: <8-byte salt>
bytes 16-63: <48 bytes ciphertext>
```

This confirms AES-256-CBC with PBKDF2: 16-byte IV is derived from the passphrase
+ salt; ciphertext length 48 = one AES block of padding beyond the flag plaintext.

### Step 4 — Extract the NetNTLMv2 hash from the SMB session

The SMB2 session in the pcap targets `143.198.94.124:445`. The dialect negotiation
selects **0x0311 (SMB 3.1.1)**, meaning the session body is encrypted. However, the
NTLMSSP authentication handshake that precedes encryption is plaintext (it's how the
session keys are bootstrapped).

Filter to SMB negotiate and session-setup frames:

```bash
tshark -r artifact.pcap -Y 'ntlmssp' -T fields \
  -e ntlmssp.auth.username -e ntlmssp.auth.domain \
  -e ntlmssp.ntlmserverchallenge \
  -e ntlmssp.auth.ntresponse
```

Relevant fields from the NTLMSSP\_NEGOTIATE / CHALLENGE / AUTHENTICATE exchange:

```
User:             APT
Domain (workgroup): WORKGROUP
Host:             KALI
SMB server name:  TRIVIAL-TO-VERITY (NetBIOS) / trivial-to-apt (DNS)

Server challenge: de4223bdc2c58d00
NTProofStr:       29b10ec063eabb61b9e426ed94ff89b1
Blob (NTResponse past NTProofStr):
  01010000000000006a4d9cccdbeddc01c80030cc79b2db82...
```

Format as a hashcat mode-5600 (NetNTLMv2) hash:

```
APT::WORKGROUP:de4223bdc2c58d00:29b10ec063eabb61b9e426ed94ff89b1:01010000000000006a4d9cccdbeddc01c80030cc79b2db8200000000020022005400520049005600490041004c002d0054004f002d00560045005200490054005900010022005400520049005600490041004c002d0054004f002d005600450052004900540059000400000003001c007400720069007600690061006c002d0074006f002d00610070007400070008006a4d9cccdbeddc010600040002000000080030003000000000000000000000000000000019c57cf48a48b5f9532f68132492f004f1347993c6214b9482bb6ff9936db4930a001000000000000000000000000000000000000900260063006900660073002f003100340033002e003100390038002e00390034002e0031003200340000000000
```

This is the exact content of `solve/ntlm.hash`.

### Step 5 — Crack the NetNTLMv2 hash

```bash
hashcat -m 5600 solve/ntlm.hash /path/to/rockyou.txt
```

Or with John the Ripper:

```bash
john --format=netntlmv2 --wordlist=/path/to/rockyou.txt solve/ntlm.hash
```

Result: password = **`mypassword`** (rockyou entry #2153). The crack is near-instant
against any common wordlist — this is intentional: the challenge difficulty lies in
*recognizing* the SMB trail, not in the crack itself.

### Step 6 — Decrypt the SMB3 session and export the keyfile

Feed the cracked password back to tshark so it can re-derive the SMB3 session
encryption keys:

```bash
tshark -r artifact.pcap \
  -o ntlmssp.nt_password:mypassword \
  -Y 'smb2' \
  --export-objects smb,solve/smb_objects
```

Wireshark with the same setting: Edit -> Preferences -> Protocols -> NTLMSSP ->
NT Password = `mypassword` -> OK, then File -> Export Objects -> SMB.

The decrypted session shows the APT reading a single file: `\keyfile.txt`
(exported by tshark as `%5ckeyfile.txt` — URL encoding of the backslash).

Contents of `solve/smb_objects/%5ckeyfile.txt` (65 bytes):

```
fa317cdb5f898ad01089b5432464052def12721f7f30f5c13d0af1f8b03e5295
```

(64 hex characters followed by a newline. OpenSSL's `-pass file:` reads the first
line and strips the newline, so the effective passphrase is the 64 hex characters.)

### Step 7 — Decrypt the flag

```bash
openssl enc -d -aes-256-cbc -pbkdf2 \
  -pass file:solve/smb_objects/%5ckeyfile.txt \
  -in solve/flag.enc
```

Output:

```
grey{7r1v14l_70_f0ll0w_7h3_5mb3_7r41l}
```

The final offline re-derivation is captured in `solve/reproduce.sh`:

```bash
#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
KEYFILE="smb_objects/%5ckeyfile.txt"
echo "keyfile: $(tr -d '\n' < "$KEYFILE")"
echo -n "flag:    "
openssl enc -d -aes-256-cbc -pbkdf2 -pass file:"$KEYFILE" -in flag.enc
```

## Flag & Lesson

```
grey{7r1v14l_70_f0ll0w_7h3_5mb3_7r41l}
```

The flag is self-describing: "trivial to follow the smb3 trail." In hindsight the
hints were explicit — the SMB server advertises itself as `TRIVIAL-TO-VERITY`, the
APT user is literally named `APT`. The challenge tests whether you *see* the SMB
session in the noise and know that SMB3 encryption does not protect against an
attacker who captures the NTLMSSP handshake.

**Key takeaways:**

1. **Protocol-hierarchy triage first.** In a noisy pcap, count packets by protocol
   before reading any content. Here it instantly isolates two sessions (HTTP and SMB)
   from thousands of TLS/QUIC/DNS packets.

2. **Access credential != decryption key.** A token that authenticates a download
   does not decrypt the downloaded payload. When an "obvious" credential fails to
   decrypt, look for a *separate* key-transport channel in the same capture.

3. **SMB3 encryption falls to a captured handshake.** SMB3 traffic is opaque in
   Wireshark by default, but the NTLMSSP authentication exchange is always plaintext.
   Cracking the NetNTLMv2 hash (hashcat -m 5600 against any common wordlist) gives
   tshark the password it needs (`-o ntlmssp.nt_password:<pw>`) to re-derive the
   session keys and export all transferred objects.

4. **Deleted-but-open files survive in process memory.** A file can be unlinked from
   the filesystem while still held open by a running process. The contents remain in
   memory (and in any subsequent memory dump) until the process exits. The
   `BEGIN_REAL_ARTIFACT` / `END_REAL_ARTIFACT` markers allow reliable carving even
   inside a multi-gigabyte noise-filled dump.

5. **Decoy flooding as anti-forensics.** Seeding a memory image with 1,000 fake keys
   and 177,663 fake flag strings (`grey{fake_flag_N}`) makes naive grep-for-flag
   completely unworkable. The countermeasure is to search for *structural* markers
   (the `Salted__` OpenSSL header, the `BEGIN_REAL_ARTIFACT` sentinel) rather than
   the plaintext secret itself.
