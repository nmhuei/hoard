# Lazing Around · Forensics · 200 pts

> **Archive Writeup** — the detailed, educational record (Markdown only; no `.tex`/`.pdf`, ADR-0003).
> Audience: future-operator / teammates / portfolio. Long enough that a teammate could reproduce the solve.
> Generated only after the operator confirms the flag was accepted.

**Flag:** `boroCTF{C0u!D_yo8_cuT_m3_Som4_sL@ck}`

## Challenge

Get back to work!

Offline challenge (no remote service). Single handout: `chal` (10.0 MB ext4 filesystem image).

## Recon

`file chal` identifies it as a Linux ext4 filesystem image. Mounting it (or using `debugfs`/`icat`) reveals the root directory contains exactly 502 entries:

- `lost+found/` (standard ext4 directory)
- 250 files named `entry_log_<N>.txt` where $N$ is odd, $1 \le N \le 499$
- 250 files named `exit_log_<N>.txt` where $N$ is even, $2 \le N \le 500$

Each file holds a short string of high-entropy random ASCII characters — anywhere from 8–20 bytes, well under 100 bytes in all cases. No file contains the flag text as plaintext. `strings chal | grep boroCTF` returns nothing.

The challenge title is the clue: **"Lazing Around / Get back to work!"** The data is loafing in *slack* — file slack space.

### What is file slack space?

ext4 (and most Unix filesystems) allocates storage in fixed-size **blocks** (here: 4096 bytes). Every file, no matter how small, consumes at least one full block. If a file is, say, 12 bytes long, the first 12 bytes of its block contain the file content; the remaining $4096 - 12 = 4084$ bytes are the **slack** — nominally zeroed but accessible by reading the raw block directly. This residue is invisible to normal file reads (`read()` stops at the inode's stored file size) but present in a raw image.

The challenge plants hidden bytes in the slack of 18 chosen files.

## Vulnerability / key insight

**General technique — file slack space in forensic images:**

Filesystem forensics routinely recovers data from regions that OS-level tools never expose to running programs:

- **File slack:** bytes between EOF (inode size) and the end of the last allocated block.
- **Block slack:** zeroed tail beyond a partial sector (older FAT/NTFS term; analogous here).
- **Unallocated clusters:** deleted-file residue.
- **MFT/$DATA slack, ADS, journal:** Windows-specific variants.

The canonical analysis tools are The Sleuth Kit (`icat -s`, `blkcat`) and `debugfs`. In a CTF context, **direct raw-image parsing** in Python is often faster and avoids mount-permission friction.

**Why it exists here:** the challenge author created 500 tiny files, each < 100 bytes, all occupying a 4096-byte block. She then wrote exactly 2 bytes into the slack region of 18 carefully chosen files — bytes positioned at offset `file_size` from the start of the data block, with the rest of the slack left zeroed.

**The key insight:** `title pun + failure of strings/grep` → nothing is stored in file content → look at the unused portion of each file's allocated block.

## Exploitation

### Step 1 — enumerate all files in the root directory

The ext4 on-disk layout:

1. **Superblock** at byte offset 1024 (inside block 0). Gives block size ($2^{10 + s\_log\_block\_size}$), here 4096 bytes.
2. **Group Descriptor Table** starting at block 1. Group descriptor 0 gives `bg_inode_table` — the block number where the inode table starts.
3. **Root inode** is inode 2 (fixed by ext4 spec). Its extent tree points to the block(s) holding root-directory entries. Walk the linear directory-entry structs (`rec_len`, `name_len`, `inode`) to collect all `(inode_number, filename)` pairs.

### Step 2 — for each file, read the data block and extract slack

For each non-`lost+found` file:

1. Look up its inode in the inode table. Inode size = 256 bytes (stored in superblock).
2. Read the 60-byte block map / extent-tree area at inode offset 40. Check the magic `0xF30A` that marks an inline extent header (nearly always present for single-block files); then read `ee_start_lo` (4 bytes at header+12+8) to get the data block number.
3. `file_size` = 4-byte `i_size_lo` at inode offset 4.
4. Slack = `image[block * 4096 + file_size : (block + 1) * 4096]`.
5. Collect non-zero bytes from the start of that slack, stopping at the first `0x00`.

### Step 3 — sort by file number, concatenate

Only 18 of the 500 files yield non-empty slack. Their numeric suffixes $N$ (from the filename) and 2-byte fragments are:

| $N$ | filename (prefix) | fragment |
|----:|---|---|
| 6 | entry_log_6 | `bo` |
| 10 | exit_log_10 | `ro` |
| 27 | entry_log_27 | `CT` |
| 40 | exit_log_40 | `F{` |
| 78 | exit_log_78 | `C0` |
| 82 | exit_log_82 | `u!` |
| 95 | entry_log_95 | `D_` |
| 109 | entry_log_109 | `yo` |
| 119 | entry_log_119 | `8_` |
| 166 | exit_log_166 | `cu` |
| 234 | exit_log_234 | `T_` |
| 255 | entry_log_255 | `m3` |
| 277 | entry_log_277 | `_S` |
| 346 | exit_log_346 | `om` |
| 351 | entry_log_351 | `4_` |
| 367 | entry_log_367 | `sL` |
| 440 | exit_log_440 | `@c` |
| 474 | exit_log_474 | `k}` |

Sorting by $N$ and concatenating: `bo` + `ro` + `CT` + `F{` + `C0` + `u!` + `D_` + `yo` + `8_` + `cu` + `T_` + `m3` + `_S` + `om` + `4_` + `sL` + `@c` + `k}` = **`boroCTF{C0u!D_yo8_cuT_m3_Som4_sL@ck}`** (36 bytes, matched braces, valid wrapper).

The leet phrase reads "could you cut me some slack" — completing the title pun.

### Dead ends / pitfalls

**The decoy.** `entry_log_355` has file content `eawd3js8pi` — the only clean-looking, non-random string among all 500 files. Three prior solve attempts (01–03) fixated on it: submitting `boroCTF{eawd3js8pi}` → Incorrect; trying base64/hex/ROT variants → nothing. It is a deliberate trap. Its slack is zeroed; it carries no data.

**Timestamps.** `atime`/`mtime`/`crtime` nanoseconds look like they could encode data — they don't. They are arithmetic artifacts of `mke2fs` batch creation. Similarly, inode `generation`, `size`, `version`, unused fields, journal blocks, and unallocated space carry no flag data.

**`strings | grep boroCTF`.** The flag never appears as contiguous text anywhere in the image because it is fragmented across 18 separate 2-byte slack residues.

### Solve script

```python
# solve/attempt-claude-04/solve_slack.py
# Reads the ext4 image directly (no mount needed).
# Pre-req: a rows.json of (ino, name, size) built from the root dir walk.
# Here shown as a single self-contained script with the dir-walk inlined.

import json, struct

rows = json.load(open("/path/to/rows.json"))   # (ino, name, size) tuples from root dir walk
IMG  = "/path/to/chal"

d          = open(IMG, 'rb').read()
bs         = 4096          # block size
inode_size = 256
gdt_off    = bs            # group descriptor table starts at block 1

# inode table block (low 32 bits at GDT+8; high 32 bits at GDT+0x28)
itable = (struct.unpack_from('<I', d, gdt_off + 8)[0] |
          (struct.unpack_from('<I', d, gdt_off + 0x28)[0] << 32))

def first_block(ino):
    """Return the data block number for a single-extent file, or None."""
    o  = itable * bs + (ino - 1) * inode_size
    ib = o + 40                              # extent/block map starts at inode+40
    if struct.unpack_from('<H', d, ib)[0] == 0xF30A:   # extent header magic
        # extent entry: 12-byte header + 12-byte first entry; ee_start_lo at +8
        return struct.unpack_from('<I', d, ib + 20)[0]
    return None

frags = []
for r in rows:
    if r['name'] == 'lost+found':
        continue
    blk = first_block(r['ino'])
    if blk is None:
        continue
    slack = d[blk * bs + r['size'] : (blk + 1) * bs]
    chunk = bytearray()
    for b in slack:
        if b == 0:
            break
        chunk.append(b)
    if chunk:
        n = int(r['name'].split('_')[-1].split('.')[0])
        frags.append((n, r['name'], bytes(chunk)))

frags.sort()
flag = b''.join(c for _, _, c in frags).decode('latin1')
print(flag)   # boroCTF{C0u!D_yo8_cuT_m3_Som4_sL@ck}
```

**Alternative tooling path (no Python):** with The Sleuth Kit,
```
# for each file: get inode, compute block, dd slack bytes
istat chal <ino>            # shows data block numbers
icat -s chal <ino>          # prints slack bytes only (TSK -s flag)
```
Then sort and concatenate the per-file outputs.

## Flag & lesson

`boroCTF{C0u!D_yo8_cuT_m3_Som4_sL@ck}`

**Why it worked:** every small file in an ext4 image occupies a full 4096-byte block regardless of content size. Reading `image[block_start + file_size : block_start + 4096]` surfaces bytes the OS never exposes. The challenge hid a 2-byte fragment in the slack of 18 files and sorted the fragments by filename number to reconstruct the flag.

**Reusable takeaway:** when a forensic image has many small files and `strings`/`grep` finds nothing, check file slack space. The analysis path is: superblock → group descriptor → inode table → per-file data block → `raw_block[file_size:]`. Tools: `icat -s` (TSK), `blkcat`, or direct Python struct parsing. A suspiciously "clean" outlier file in an otherwise noisy dataset is a classic decoy; exhaust all other channels before treating it as the answer.
