# Crimewatch

- **Category:** forensics
- **Points:** 1000 (1 solve)
- **Competition:** Grey Cat The Flag 2026 — Qualifiers
- **Author:** x44ylan
- **Status:** Solved externally by a teammate
- **Flag:** not captured locally

## Note

This challenge was **solved by a teammate on the CTFd platform**; the accepted
flag was never recorded in this workspace. As a teammate-external solve (flag not captured locally), this file records the local
triage and the (now fully understood) flag mechanism. It **contains no flag** —
deriving it requires the four case answers we never reconstructed locally, and
nothing is invented here.

> Provenance: the handout tarball was extracted into `handout/crimewatch/`.
> `flag.py` and the small image `b` are kept in git; the 1.39 GB raw evidence
> image `a` is git-ignored (over GitHub's 100 MB limit — re-obtain by
> re-extracting the original handout). The redundant `.tar.gz` was removed.

## Challenge

> silent mode

Offline handout (`crimewatch.tar.gz`, ~1.3 GB) extracts to `crimewatch/`:

| File | Type | Size | Role |
|---|---|---|---|
| `a` | QEMU QCOW2 image (v3) | 6.4 GB virtual / 1.39 GB actual | primary evidence disk |
| `b` | QEMU QCOW2 image (v3) | 18 MB virtual | secondary disk |
| `flag.py` | Python | 1.7 KB | flag decryptor / answer checker |

## The flag mechanism (from `flag.py`)

This is a pure **digital-forensics investigation** challenge — there is no
crypto break. `flag.py` holds a fixed AES-GCM blob and decrypts it only when you
supply the correct case reconstruction:

- `NONCE = "crimewatch!"` (hex `6372696d65776174636821`), plus a fixed
  `CIPHERTEXT` (45 bytes) and `TAG` (16 bytes).
- You must answer **four case questions** and pass them as argv:
  1. Which **TeleChat** account/chat is supplying the courier with vape stock?
     (handle with leading `@`)
  2. What **car plate number** (connected to the supplier's import method) is
     recoverable from **deleted image/cache** evidence? (uppercase, no spaces)
  3. Which TeleChat contact is the **most recent buyer** awaiting delivery?
     (lowercase)
  4. What **coordinates** identify the pickup point? (decimal `lat,long`, 2 dp)
- The four normalised answers are joined `supplier|plate|buyer|coordinates`,
  hashed with **SHA-256** to form the AES key, and `AESGCM(key).decrypt(NONCE,
  CIPHERTEXT+TAG)` yields the flag. The GCM tag means a wrong reconstruction
  fails closed ("Wrong case reconstruction") — so the flag is gated entirely on
  the forensic answers being exactly right.

## Approach

Mount/inspect the two QCOW2 disks (e.g. `qemu-nbd` + loop-mount, or convert with
`qemu-img`) and investigate the **TeleChat** messaging app data, **deleted
image/cache** artifacts (for the plate), contact/recency metadata (for the most
recent buyer), and location data (for the pickup coordinates). The "**silent
mode**" title is the thematic framing for a phone seized in silent mode. With
the four answers, `python3 flag.py <supplier> <plate> <buyer> <coordinates>`
prints the flag locally — no network, fully self-contained.

## Where it stalled

Our local session treated the larger image as encrypted Android storage and
chased an `fscrypt` / hardware-wrapped-KDF angle, stalling at a nested
"content layer" before pivoting to the (correct) investigate-the-app-data
framing that `flag.py` makes explicit. A teammate solved it on the platform
first; we never reconstructed all four answers, so no flag is recorded here.
With `flag.py` retained, the challenge is fully reproducible offline by anyone
who works the disk images.
