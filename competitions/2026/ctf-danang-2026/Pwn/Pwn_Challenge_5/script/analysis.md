# Prompt Cache Gateway analysis

No local binary or source was distributed. The live service exposes a UAF and
double free: `clear` frees a slot buffer without clearing the slot metadata,
and `write` still accepts data through that stale pointer.

The exploit fills six 0x30 tcache chunks, then reads a freed `fd` pointer to
derive neighboring heap addresses. It clears slot 5, overwrites its tcache key
through the UAF, and clears it again to bypass double-free detection. Writing
`0x404040` into the duplicate's `fd` makes the second allocation overlap slot
0 metadata. Replacing slot 0's emit hook with `0x401451` (the true win function
entry point that invokes `getenv("FLAG")`) and printing slot 0 retrieves the real
flag. Calling mid-function at `0x401470` skipped `getenv` and fell through to the
placeholder string `flag{tcache_local_placeholder}`.
