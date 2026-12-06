# NeuroCache analysis

`clear` frees the cache buffer but leaves the pointer behind.  More directly,
`prompt` replaces the current cache pointer with a heap buffer entirely filled
from attacker supplied hex.  The length field only limits allocation sizing;
the hex decoder accepts up to 256 output bytes, so `prompt 32` provides a
272-byte allocation and enough room to forge the cache object.

`continue` treats the buffer as this layout:

| Offset | Meaning |
|---:|---|
| `0x00` | displayed magic |
| `0x08` | displayed token count |
| `0x10` | checksum of 32 bytes at `0x20` |
| `0x20` | checksum input |
| `0x40` | finalize function pointer |

It verifies the checksum then calls the pointer at `0x40`.  The non-PIE
function at `0x401336` prints the privileged-path message and executes
`/bin/dash`, so setting that callback gives a shell.
