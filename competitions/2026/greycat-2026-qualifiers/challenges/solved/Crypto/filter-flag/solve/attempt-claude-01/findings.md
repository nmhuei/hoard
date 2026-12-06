---
model: claude/opus T2
approach: PCBC truncation oracle — submit ciphertext minus last block to leak all but final block via printable-filter decryption oracle
outcome: partial (exploit built + verified offline; service unreachable; teammate captured flag on platform)
---

## Notes
- 2026-05-30 claude/opus T2: Analysed `handout/server.py`. Identified AES-PCBC with printable-filter decryption oracle. Flag blocks are ASCII → printable once sent back through oracle. Refused only exact `encrypted_flag`.
- Developed truncation exploit: submit `[C_1..C_{N-1}, X]` (X ≠ C_N) → blocks 1..N-1 decrypt identically to flag blocks (ASCII → printable → leaked), final block swapped so submission not refused.
- Built and validated `selftest.py` offline against a local PCBC implementation — exploit confirmed correct.
- Attempted live connection to `challs.nusgreyhats.org:37167` → connection-refused. Host up (neighbour port 37267 open), so service was down or port rotated. Set `watch.py` to poll for service recovery.
- Service never came back up during our session. Teammate solved independently on the platform; flag not captured locally.
