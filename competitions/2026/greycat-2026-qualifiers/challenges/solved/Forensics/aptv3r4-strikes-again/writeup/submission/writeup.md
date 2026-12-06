# APTV3R4_STRIKES_AGAIN  (Forensics — 705)

**Flag:** `grey{7r1v14l_70_f0ll0w_7h3_5mb3_7r41l}`

## 1. Solve script

- `exploit.py` — pulls `mem_dump.dmp` from the live token-authed vault and carves the real `flag.enc` (with `/proc/fd` traversal fallback baked in).
- `reproduce.sh` — offline final step: re-derives the flag from the carved `flag.enc` + the SMB-exfiltrated keyfile via `openssl enc -d -aes-256-cbc -pbkdf2`.
- `ntlm.hash` — the extracted hashcat mode-5600 (NetNTLMv2) hash, cracked to recover the SMB password.

## 2. TL;DR — vulnerability & solution

A noisy 22 MB pcap hides two real sessions. Plaintext HTTP leaks a 67-char vault token; downloading the vault's `mem_dump.dmp` exposes the encrypted flag held open in memory (`time.sleep(999999)`) amid 1,000 decoys — carve it via `BEGIN_REAL_ARTIFACT` markers into a 64-byte OpenSSL `Salted__` blob. The token is only an access credential, not the key. The real keyfile was exfiltrated over encrypted SMB3; the plaintext NTLMSSP handshake yields a NetNTLMv2 hash cracking to `mypassword`. Feed it to tshark to decrypt SMB3, export `keyfile.txt`, then `openssl` decrypts the flag.

## 3. Model & time

Solved with **Claude Opus** — roughly **2–3 hours** of active work.

## 4. Steering / prompts (chain-of-thought)

- "This pcap is mostly QUIC/TLS/DNS noise — run protocol-hierarchy triage first, only the HTTP and SMB sessions are real."
- "The 67-char token decrypts nothing across every cipher/KDF combo — stop treating it as a passphrase, it's just the vault access credential. The decryption key must come from a different channel in the same capture."
- "The vault holds the flag open but never on disk — pull `mem_dump.dmp` and carve on the `BEGIN_REAL_ARTIFACT` sentinel, not on `grey{` (177k decoy flags)."
- "SMB3 (0x0311) is encrypted, but the NTLMSSP handshake is plaintext — extract the NetNTLMv2 hash, crack it, and feed `-o ntlmssp.nt_password:` to tshark to decrypt the session and export the keyfile."
- "The flag text and `TRIVIAL-TO-VERITY` / `APT` hostnames confirm the SMB trail is the intended path — follow it."
