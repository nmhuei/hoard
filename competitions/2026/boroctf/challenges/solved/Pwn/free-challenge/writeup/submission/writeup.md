# Free Challenge — Pwn — 300 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{free_yourself_into_tcache}`

## 1. Solve script

`solve/solve.py` — run `python3 solve.py --remote` to capture the flag from the remote service.

## 2. TL;DR — vuln + how to solve (≤100 words)

`close_report()` frees the `report` struct without NULLing the global pointer, giving a UAF. The freed `0x20` tcache chunk's `fd` field overlaps `report->title`, so `edit()` through the dangling pointer poisons tcache with `fd = &report` (the global pointer at `0x4040c0`). A second allocation of the same size returns `&report` as a writable buffer; writing `&target` into it redirects the global pointer to the pre-filled `target` struct (which holds the flag). Reading the report then prints `target.file_data` — the flag — untouched. No PIE means no leak needed.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~1 attempt session.

## 4. Steering / particular prompts

Noted that glibc 2.31 `tcache_get` zeroes `chunk+8` on allocation — allocating the report struct directly onto `target` would zero `target.file_data` (the flag pointer). The fix was to aim the second allocation (file_data malloc) at `&report` instead, then overwrite the global pointer indirectly via `fgets`, leaving `target` intact.
