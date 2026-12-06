# Worthful Glory  ·  Misc · 200 pts

## Challenge

The sysadmin left behind a single photo of the Boro football field. He said the key was a field goal on game day. We need to recover the corrupted log file he hid, unlock it, and find the flag.

Remote: None (offline).

## Handout

- `football_field.jpg` (1.2 MB)

## Analysis

Repaired the corrupted SOI (`67 67`/"gg" → `ff d8`) yielding a clean Freehold Boro Colonials night-game photo (#75 carrying the US flag → "Worthful Glory"/Old Glory). Exhaustive stego sweep (steghide/stegseek over rockyou + ~3000 themed phrases, outguess/jsteg/LSB/binwalk/foremost, clean marker walk) found no recoverable payload; only F5 left unruled (Java compile blocked by policy). Intended path appears to be OSINT → identify the specific game/field goal → derive the steghide passphrase. **Stuck at comp close:** image repaired but the hidden log was never extracted — needs browser reverse-image search to identify the real game and its game-winning field goal (the passphrase), not doable with Read+curl.
