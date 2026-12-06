# Analysis: Misc Challenge 4 (FAT32 Deleted File Recovery)

## 1. Challenge Overview
- **Category**: Misc
- **Challenge ID**: 100
- **Name**: Misc Challenge 4
- **Points**: 94
- **Instance**: `https://6f4ffbea-41aa-40d7-914d-234706a93786.172.31.102.101.nip.io/`
- **Description**: *"The Sensitive File Was Deleted, and Its Bytes Were Assured This Made Them Truly Private."*
- **Primary Artifact**: `workstation.img` (12 MiB FAT32 partition dump)

## 2. Reconnaissance & Filesystem Structure
The challenge dashboard ("Cold Storage Evidence Archive - IR-042") provides a 12 MiB raw block device dump (`workstation.img`) formatted as FAT32:
- OEM-ID: `mkfs.fat`
- Sector size: 512 bytes
- Sectors per cluster: 1 (cluster size = 512 bytes)
- Reserved sectors: 32
- FAT tables: 2
- Sectors per FAT: 189
- Root directory cluster: 2
- First data sector: $32 + (2 \times 189) = 410$ (byte offset `0x33400`)

## 3. Forensic Analysis & Carving
Listing directory entries in `workstation.img` via The Sleuth Kit (`fls -f fat32`) revealed:
```
r/r 3:    WORKSTATION (Volume Label Entry)
r/r 4:    README.txt
r/r 7:    meeting-notes.txt
r/r 9:    model_card.md
r/r 11:   changelog.md
r/r 12:   scratch1.log
r/r 13:   scratch2.log
r/r * 14: _RAINI~1.TXT
```
The asterisk `*` identifies an unallocated/deleted entry (`inode 14`).

### FAT32 Directory Entry Mechanics
In FAT directory entries (32 bytes per record):
- When a file is deleted, the filesystem marks byte 0 of its 8.3 entry with `0xE5` (rendered as `_`).
- The FAT allocation table marks the cluster chain as unallocated, but the directory entry's starting cluster pointer and 32-bit file size remain intact until overwritten.
- Parsing entry 11 at root directory offset:
  - Starting cluster: `0x00000007` (Cluster 7)
  - Recorded file size: 250 bytes
  - Cluster byte offset: $\text{data\_offset} + (7 - 2) \times 512 = 0x33400 + 0xA00 = 0x33E00$.

### Recovered Content
Reading 250 bytes from byte offset `0x33E00` recovers the complete plaintext:
```
VinAI training-run credentials
-------------------------------

model:     NovaLLM-3.5-eval
dataset:   internal-2026-Q2
checksum:  b3c9e26d0af5c1a2

redemption flag: flag{9cff9d9b-60b4-4604-b4b1-0a4dbcb759e9}

(do not commit this to source control.)
```

## 4. Result
- **Flag**: `flag{9cff9d9b-60b4-4604-b4b1-0a4dbcb759e9}`
