# greynote — Pwn

**Flag:** `grey{i sure hope you didn't cheese that challenge somehow U_U}`

## 1. Solve script

`writeup/submission/solve/solve.py` — remote transport + kCTF PoW solver; requires the statically-compiled `exploit` binary alongside it (`writeup/submission/solve/exploit.c` / prebuilt `exploit`).

## 2. TL;DR (≤100 words)

`greynote.ko` exposes four ioctls over a dedicated `0x400` kmem cache. `GN_FREE` does not clear `notes[idx]`, giving a UAF read/write on freed slab objects. Draining all 4096 note slots returns the cache pages to the buddy allocator; 320 forked children then spam `setresuid/setresgid` to pack those pages with `struct cred` objects. Stale note reads scan for the uid=1000 fingerprint; matching slots are patched in place (zero UIDs, max caps). Rooted children read `/flag`. No KASLR leak required.

## 3. Model + time

- Attempt 01: Codex / gpt-5.5 — confirmed UAF + `msg_msg` cross-cache primitive; stuck on KASLR bridge. (Medium effort, ~1 session.)
- Attempt 02: Codex / gpt-5.5 — solved via cross-cache `cred_jar` path. (Medium effort, ~1 session.) Flag self-verified via nonce gate, submitted autonomously under `flag_submission: auto`.
- Total wall-clock: approximately 2–3 hours across both sessions.

## 4. Steering / prompts

Attempt 01 identified the UAF and built a strong `msg_msg` spray primitive but could not bridge to a KASLR leak. The handoff to attempt 02 named those dead ends explicitly and steered toward a KASLR-free cred-patching approach; the model independently chose `cred_jar` cross-cache overlap without further human steering.
