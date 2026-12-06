# greynote  ·  Pwn · 964 pts

## Challenge

**Remote:** `nc challs.nusgreyhats.org 31367`

Just a really normal pwn challenge, nothing special... Right?

## Handout

- `dist-greynote.zip`

## Analysis

- Codex attempt 01 reversed `greynote.ko`: `/dev/greynote` exposes alloc/free/read/write ioctls over a custom `0x400` kmem cache; free does not clear `notes[idx]`, giving stale-pointer UAF read/write and repeat-free.
- Runtime allocator probes confirmed the cache is dedicated (`aliases=0`, `object_size=1024`, `objs_per_slab=16`, `order=2`, `sheaf_capacity=12`) and that freed note contents are not overwritten by visible freelist metadata.
- Best confirmed primitive: allocate/free all 4096 notes, then spray `msg_msg` with `msgsz=0x3d0`; stale note reads overlap message headers reliably (`probe_reclaim.c`: `changed=1430 msg_hits=1412`). This leaks heap pointers and gives controlled corruption of `struct msg_msg` headers.
- Codex attempt 02 solved without KASLR: after full greynote cache drain, child `setresuid/setresgid/setfsuid` loops allocate `struct cred` objects from `cred_jar` on old note slabs. Stale note reads identify creds by eight UID/GID `1000` words; stale writes zero UID/GID and set caps, letting rooted children read `/flag`. Live candidate self-verified by nonce gate: `grey{i sure hope you didn't cheese that challenge somehow U_U}`.

## Dead ends

- Direct small `msg_msg` spray before draining the greynote cache did not reclaim stale notes; corrected size and full-cache drain were required.
- `/dev/ptmx` spray failed (`ptmx=0`) and the pipe-buffer spray did not produce a clean kernel text leak, so the KASLR/arbitrary-write bridge remains unsolved.
- Medium-effort first pass (attempt-codex-01) stuck on the kernel exploit: confirmed `greynote.ko` UAF in `/dev/greynote`, built a reliable full-cache-drain + `msg_msg` spray (`msgsz=0x3d0`) cross-cache overlap leaking heap pointers from `msg_msg` headers (`changed=1430 msg_hits=1412`) — but no clean KASLR/kernel-text leak or arbitrary-write bridge (ptmx/pipe-buffer follow-ups didn't yield it). Strong primitive; high-effort retry or GPT handoff to bridge to RIP/arb-write.
