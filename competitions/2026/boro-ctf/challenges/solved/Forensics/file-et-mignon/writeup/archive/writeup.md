# File-et Mignon · Forensics · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{y0u_c4rv3d_th3_v01d_l1k3_4_ch3f}`

## Challenge

> Don't try to bite off more than you can chew.

Offline challenge. Single handout: `filet_mignon_challenge.tar.gz` (344 bytes on disk).

## Recon

The title is the first clue: "filet mignon" → **file** + **et** (French "and") + **mignon** (cute/small) — the whole name is a pun on "GNU sparse **file**". The hint "don't bite off more than you can chew" drives it home: the file claims a monstrous size that you cannot simply extract.

```
$ tar tzvf filet_mignon_challenge.tar.gz
-rw-r--r-- 0/0  10995116277760 ... filet_mignon.bin
```

The listed member `filet_mignon.bin` has a **logical size of $\approx 10$ TB** ($10{,}995{,}116{,}277{,}760$ bytes = $10 \times 2^{40}$). But the compressed archive is only 344 bytes and inflates to just 40 960 bytes (80 × 512-byte tar blocks). Something is drastically mismatched — this is a **GNU sparse tar**.

Decompress to inspect the raw tar:

```
$ gunzip -c filet_mignon_challenge.tar.gz > inner.tar
$ wc -c inner.tar
40960
```

Examining the tar header of `inner.tar` reveals the GNU sparse extension: the `typeflag` byte is `'S'` (GNU sparse regular file) and the size field is encoded with a base-256 (`0x80`-prefixed) value reaching 10 TB. The sparse map in the GNU extension header records a small number of non-contiguous data extents — i.e. the actual payload is only a handful of 512-byte blocks.

## Vulnerability / key insight

**GNU sparse tar** allows an archive to represent a file with large "holes" (the logical content of `/dev/zero` between real data regions) without storing the zeros. The format records `(offset, size)` pairs in the header; only the real data blocks are physically present in the archive. This is the tar analogue of a sparse file on an `ext4` / `XFS` filesystem.

The challenge author exploited this to hide flag fragments at **specific logical offsets** inside a fake 10 TB file. The fragments are dispersed far apart (stepping by $\approx 4096$ bytes in logical space), but in the archive they are stored back-to-back in consecutive 512-byte blocks. A naive `tar xf` would attempt to allocate and seek through 10 TB of disk; the challenge title warns you not to try.

The key skill is **reading the raw tar byte stream** rather than letting the OS materialise the sparse file:

- GNU sparse maps give you the logical offset and length of each data segment.
- The corresponding physical data blocks appear in archive order immediately after the header.
- Extracting in offset order and concatenating yields the plaintext flag.

## Exploitation

### Step 1 — identify the sparse blocks

Inspect the GNU sparse header manually or iterate the archive:

```python
import tarfile, struct

with tarfile.open("inner.tar", "r:") as tf:
    for member in tf.getmembers():
        print(member.name, member.size, member.sparse)
```

`member.sparse` (Python's `tarfile` module exposes it as a list of `(offset, size)` tuples) shows:

| Logical offset (bytes) | Length (bytes) | Content |
|---|---|---|
| 1024 | 5 | `boroC` |
| 5120 | 5 | `TF{y0` |
| 9216 | 5 | `u_c4r` |
| 13312 | 5 | `v3d_t` |
| 17408 | 5 | `h3_v0` |
| 21504 | 5 | `1d_l1` |
| 25600 | 5 | `k3_4_` |
| 29696 | 5 | `ch3f}` |

Eight fragments × 5 bytes = 40 characters. Each sits in its own 512-byte data block (the rest of the block is null-padded).

### Step 2 — extract and concatenate

Read the raw blocks from `inner.tar` in archive order (which matches ascending logical offset order here) and pull out the first 5 bytes of each:

```python
import tarfile

flag_parts = []
with tarfile.open("inner.tar", "r:") as tf:
    for member in tf.getmembers():
        if member.issparse():
            f = tf.extractfile(member)
            for (offset, size) in member.sparse:
                f.seek(offset)
                flag_parts.append(f.read(size).decode())

flag = "".join(flag_parts)
print(flag)
```

Output:

```
boroCTF{y0u_c4rv3d_th3_v01d_l1k3_4_ch3f}
```

### Alternate manual verification

```bash
# Expand into a sparse file using only ~32 KB of real disk blocks:
tar --sparse -xf inner.tar
# Then read at each known offset:
dd if=filet_mignon.bin bs=1 skip=1024 count=5
# => boroC  (repeat for each offset)
```

## Flag & lesson

```
boroCTF{y0u_c4rv3d_th3_v01d_l1k3_4_ch3f}
```

**Why it worked:** GNU sparse tar stores only non-zero data blocks alongside a sparse map. The flag was never in the "void" — it was in the handful of real blocks, addressed by their logical offsets. Once you stop trying to materialise the 10 TB file and instead read the archive structure directly, the flag assembles trivially.

**General lesson:** when a tar archive contains an absurdly oversized member, inspect the header for sparse map entries (`typeflag == 'S'`, GNU extension, or PAX `GNU.sparse.*` attributes). The real data is always present; only the layout in logical space is inflated. Python's `tarfile` module handles sparse members natively — use `member.sparse` and `extractfile()` + `seek()` rather than a full extraction to disk.
