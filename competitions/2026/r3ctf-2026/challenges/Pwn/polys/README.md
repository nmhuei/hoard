# polys  ·  Pwn

## Challenge

_ret2shell challenge id `18` · game 1 · score 1000 (initial 1000, decay 30, min 100)_
_Category inferred (R3CTF does not disclose categories) — organiser label unknown; discipline set at solve time._

### polys

Perhaps this is already technology from a bygone era...

## Handout

`polys_attachments.zip` → `polys` ELF + libc.so.6 + ld-linux + Dockerfile/compose/start.sh. Full pwn harness → binary exploitation (not crypto).

**Remote:** spin up via `POST /api/game/1/challenge/18/instance`, then `GET /api/game/1/instance` → `exposed_ports[].address`. See comp README 'ret2shell API map'.

## Analysis

## Dead ends

- Codex attempt 01: multiply index truncation is real (`uint32 -> byte`, signed `> 0x3f` check lets `128..255` through), and OOB slot `253` gives a controlled low-byte edit of a heap pointer. A top-chunk overwrite can be reached, but the direct House-of-Force route aborts on modern glibc top-size checks and fixed `malloc(0x200)` calls leave no arbitrary-size allocation to steer.
