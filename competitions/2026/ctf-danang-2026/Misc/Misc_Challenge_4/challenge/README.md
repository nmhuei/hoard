# Misc Challenge 4

| Property | Value |
| :--- | :--- |
| **Category** | `Misc` |
| **Points** | `94` |
| **Solves** | 7 |
| **Tags** | `difficulty:easy` |

## 📝 Description

The Sensitive File Was Deleted, and Its Bytes Were Assured This Made Them Truly Private.


## 📦 Files & Resources

- `workstation.img`: 12 MiB FAT32 partition dump downloaded from `https://6f4ffbea-41aa-40d7-914d-234706a93786.172.31.102.101.nip.io/workstation.img`.

## 🚩 Flag & Solution

- [x] Solved

```
flag{9cff9d9b-60b4-4604-b4b1-0a4dbcb759e9}
```

### Writeup / Notes

1. The challenge provides a FAT32 disk dump `workstation.img` where a sensitive file was deleted.
2. In FAT32 directory tables, deleting a file replaces its first filename character with `0xE5`, while its starting cluster pointer and size in the 32-byte directory record remain intact.
3. Analysis with The Sleuth Kit (`fls -f fat32`) or custom FAT32 parser identified deleted directory entry `_RAINI~1.TXT` (inode 14) pointing to cluster 7 with size 250 bytes.
4. Carving cluster 7 (offset `0x33e00`) revealed `training_run_credentials.txt` containing the flag:
   `flag{9cff9d9b-60b4-4604-b4b1-0a4dbcb759e9}`.
