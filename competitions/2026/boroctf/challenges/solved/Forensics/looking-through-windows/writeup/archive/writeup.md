# Looking through Windows · Forensics · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{f!l3_f0r3nsics_FTW!!}`

## Challenge

> My friend thinks he can hide his secrets from me by deleting them...
>
> Who's gonna tell him?

Offline challenge. Single handout: `challenge.zip` (202.4 KB).

## Recon

Unzipping the handout reveals `challenge.vhd` — a 50 MB virtual hard disk image. `mmls challenge.vhd` (SleuthKit) shows one partition:

```
NTFS (0x07)   Start: 128   End: 102399   Length: 102272   Slot: 2
```

`fls -o 128 -r -p challenge.vhd` lists all file system entries. Two deleted entries in the Recycle Bin stand out:

```
d/d * 38:   $RECYCLE.BIN/S-1-5-21-.../
r/r * 39:   $RECYCLE.BIN/.../RIFYI8L.zip   (the deleted content)
r/r * 43:   $RECYCLE.BIN/.../IIFYI8L.zip   (the $I metadata record)
```

The `$I` record (inode 43) contains the original filename. Extracting it:

```bash
icat -o 128 challenge.vhd 43 | xxd
```

Shows: original path `B:\flag.zip`, original size 191 bytes (`0xBF`).

Extracting the deleted content (inode 39):

```bash
icat -o 128 challenge.vhd 39 > flag.zip
```

`flag.zip` (191 bytes) contains a single entry `flag.txt` encrypted with **ZipCrypto, Store** (no compression). Key zip metadata: uncompressed size = 29, packed = 41 (12-byte encryption header + 29 data bytes), CRC32 = `0xfa2b3a69`.

## Vulnerability / key insight

Two layered techniques are at play:

**1. NTFS Recycle Bin recovery.** Windows "deletes" files by moving them to `$RECYCLE.BIN` with a renamed content file (`$R<random>.<ext>`) and a paired `$I<random>.<ext>` metadata stub. The content remains fully recoverable until the sectors are overwritten. SleuthKit's `fls` + `icat` tools read the raw disk at the partition offset and extract both files regardless of whether the host OS would show them as deleted. The general lesson: **"deleted" on NTFS is not erased** — the inode is marked unallocated but the data clusters are untouched.

**2. ZipCrypto password cracking via dictionary + CRC prefilter.** ZipCrypto (PKWARE's legacy stream cipher) has a known-plaintext attack (bkcrack) that requires at least 12 contiguous known bytes of plaintext. For a 29-byte file whose content we don't know, the flag prefix `boroCTF{` gives only 8 bytes — just short of the minimum, even if a trailing CRLF/newline is assumed. The file ends at `}` with **no newline** (exactly 29 bytes), so bkcrack is a dead end.

The viable path is **dictionary cracking**: for each candidate password, initialise the ZipCrypto key schedule, decrypt the 12-byte header, check the final header byte against the known CRC high byte (`0xfa`) as a cheap prefilter, then fully decrypt and CRC32-verify the 29-byte payload. This is $O(N)$ in the wordlist size with a very low false-positive rate (the two-level check rejects $\approx 255/256$ wrong passwords before the full decrypt).

## Exploitation

### Step 1 — extract the VHD and recover the deleted zip

```bash
# Inside the Docker sandbox with sleuthkit installed:
cd /work
mmls challenge.vhd                        # confirm NTFS @ sector 128
fls -o 128 -r -p challenge.vhd | grep -i recycle  # find the $R/$I pair
icat -o 128 challenge.vhd 43 | xxd       # read $I: confirm original name flag.zip
icat -o 128 challenge.vhd 39 > flag.zip  # extract the recycled content
```

### Step 2 — inspect the zip

```bash
unzip -v flag.zip
# Archive:  flag.zip
#   Length   Method    Size  Cmpr    Date    Time   CRC-32   Name
# --------  ------  ------  ----  ----------  -----  --------  ----
#       29  Stored      41   41%  2025-??-??  ??:??  fa2b3a69  flag.txt
```

ZipCrypto + Store, 29 bytes plaintext — no compression means the ciphertext length equals the plaintext length (plus the 12-byte header). CRC32 = `0xfa2b3a69`.

### Step 3 — pure-Python ZipCrypto cracker against rockyou

The bkcrack KPA was attempted first (attempt-claude-01) but failed: guessing a trailing newline to reach 12 bytes produced apparently unique keys whose decryption gave garbage (CRC mismatch — a false positive from the underspecified plaintext). The correct approach is password dictionary search.

`zipcheck.py` implements the ZipCrypto key schedule and decryption from scratch in Python and validates a candidate password in $O(41)$ operations:

```python
# zipcheck.py (core — see writeup/submission/solve/zipcheck.py for full source)
def run(pw):
    k0=0x12345678; k1=0x23456789; k2=0x34567890
    for b in pw:
        k0=cb(k0,b); k1=(k1+(k0&0xff))&0xffffffff
        k1=(k1*134775813+1)&0xffffffff; k2=cb(k2,(k1>>24)&0xff)
    out=bytearray()
    for i,c in enumerate(ct):           # ct = 41-byte ciphertext
        t=(k2|2)&0xffff; ks=((t*(t^1))>>8)&0xff; p=c^ks
        k0=cb(k0,p); k1=(k1+(k0&0xff))&0xffffffff
        k1=(k1*134775813+1)&0xffffffff; k2=cb(k2,(k1>>24)&0xff)
        out.append(p)
        if i==11 and out[11]!=CHECKHI: return None  # prefilter on CRC high byte
    data=bytes(out[12:])
    if (zlib.crc32(data)&0xffffffff)==EXPECT: return data
    return None
```

`rockyou_run.py` feeds `rockyou.txt` line by line (as raw bytes — some passwords are non-ASCII):

```bash
# Host, inside the solve folder:
python3 rockyou_run.py /path/to/rockyou.txt
# ~16 minutes CPU time on Apple Silicon (pure Python, ~14 M passwords/min effective)
# FOUND: b'forget92936281' -> b'boroCTF{f!l3_f0r3nsics_FTW!!}'
```

Password: `forget92936281`. The flag is the decrypted plaintext directly.

### Step 4 — verify

```bash
unzip -P forget92936281 flag.zip flag.txt && cat flag.txt
# boroCTF{f!l3_f0r3nsics_FTW!!}
```

CRC32 of `flag.txt` = `0xfa2b3a69` — matches stored value. 29 bytes, no newline.

## Flag & lesson

```
boroCTF{f!l3_f0r3nsics_FTW!!}
```

Two reusable techniques:

- **NTFS Recycle Bin forensics:** Windows deletion is recoverable via SleuthKit `fls`/`icat` at the raw partition offset. The `$I` file gives provenance (original path + size); the `$R` file is the intact data. Standard disk-forensics workflow for any "deleted file" challenge on a VHD/VMDK/raw image.

- **ZipCrypto dictionary attack with CRC prefilter:** when a ZipCrypto-encrypted entry is too short for bkcrack's KPA (< 12 known plaintext bytes), fall back to a dictionary search. A two-level check — header byte 11 against the CRC high byte, then full CRC32 on the decrypted data — makes the inner loop cheap enough to exhaust rockyou in pure Python in reasonable time. For performance-critical work, the same approach translates directly to C or a hashcat rule.
