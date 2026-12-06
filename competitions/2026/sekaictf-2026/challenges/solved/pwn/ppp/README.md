# ppp  ·  pwn · 141 pts

## Challenge

**Remote:** `nc ppp.chals.sekai.team 1337`

*insert your typical "you might need a 0day for this" description*

> [!NOTE]
> This is a 0day challenge and we are hoping you keep th{is|ese} 0day{|s} to yourself until the vulnerabilit{y|ies} {is|are} patched.

> [!CONNECTION]
> nc ppp.chals.sekai.team 1337

## Handout

- `pwn_ppp.tar.gz`

## Analysis

- Codex attempt 01 confirmed the vulnerable surface: `afc_list` is the host AFC client, so the solver controls malicious AFC device responses. In libimobiledevice commit `fa0f79190142bc309307967c058f89c1b36eb6b8`, `afc_receive_data()` allocates from `entire_length` but receives `this_length`, giving a heap overflow before `make_strings_list()` strdup allocation.
- A local app-stage exploit is available at `solve/attempt-codex-01/exploit_got.py`: 0x30 receive-buffer overflow, tcache poison to `free@GOT`, write `system`, then make `free_list()` execute a padded `/readflag sekai ppp #AAAA` string. It prints the local dummy `SEKAI{REDACTED}` against `ppp-app:latest`.
- GPT attempt 01 added an offline AFC shim and `solve/attempt-gpt-01/solve.py` that replays the known heap shape locally: a one-entry `ls` response grooms a reusable receive chunk before a freed 0x20 list chunk; the overflowing response preserves the next chunk size with `p64(0x21)`, poisons the tcache fd to `free@GOT`, writes a function pointer with `strdup`, and lets reverse-order `free_list()` call `/readflag sekai ppp #AAAA`. The shim run self-verifies the dummy `SEKAI{REDACTED}` only.
- GPT attempt 01 explains the failed base-independent `free@GOT -> printf@plt` leak: the normal groom calls `free_list()` and resolves the host binary's lazy `free@GOT` to libc `free` before the poison; `strdup` of the low PLT address can only write bytes through the first NUL (`c0 11 40 00` for `0x4011c0`), leaving/zeroing the wrong high bytes rather than producing a valid `printf@plt` pointer.
- GPT attempt 02 found a second, non-libimobiledevice bug in `src/afc_list.c`: `read_line()` uses a 256-byte stack `tmp` buffer but never checks `n` before `tmp[n++] = c`; disassembly places the canary at `tmp+0x108`, and `solve/attempt-gpt-02/check_readline_overflow.py` demonstrates a stack-smash abort with an overlong command. No offline canary leak was found.
- GPT attempt 02 tested a base-independent unresolved-`free@GOT` leak idea using status-only AFC operations to avoid resolving `afc_list`'s `free@GOT` before poisoning. The local `afc_shim_status.c`/`probe_nofree.py` trace shows the adjacent freed 0x20 chunk can be created and its fd overwritten, but only one 0x20 tcache entry is present; tcache count drops to zero after the first `strdup()`, so the second `strdup()` does not return the GOT target.
- GPT attempt 03 combined the libimobiledevice AFC heap overflow with the wrapper's `read_line()` stack overflow. The new local verifier `solve/attempt-gpt-03/solve_dual_stage.py` grooms both 0x20 and 0x30 tcache bins, partially changes resolved `free@GOT` into a one-byte libc `ret`, writes a command string at `0x404050`, and overlaps that write so `__stack_chk_fail@GOT` becomes the `read_line` `leave; ret` epilogue. Triggering the stack overflow via EOF avoids the intentionally corrupted `memcpy@GOT`, leaks `puts@GOT` with ROP, and then reruns the heap stage to call `system(0x404050)`. The offline shim self-verifies the dummy `SEKAI{REDACTED}`.
- **NEXT STEP (codex-03) — the dual-stage exploit is COMPLETE and self-verified end-to-end offline (incl. the libc leak); the ONLY missing piece is running it against the LIVE remote.** GPT was offline-only and couldn't connect. The live-ready exploit is locally at **`solve/attempt-gpt-06/solve_dual_stage.py`** (with `afc_shim_dual.c` + the matching `libimobiledevice-1.0.so.6`). Task: adapt/point `solve_dual_stage.py` at the real service **`nc ppp.chals.sekai.team 1337`** (it speaks the AFC protocol over that socket), run it, leak the remote libc base, and capture the real `SEKAI{...}` flag (it execs `/readflag sekai ppp`). Build/test in the sandbox (HARD RULE #2); the remote connection is the challenge's own service (allowed). Self-verify the captured flag round-trips, then report it.

## Dead ends

- Codex attempt 01 did not recover the live flag. Remote final-runtime libc/system address differs from the local app-stage base or is otherwise not reproduced by the local Docker/Rosetta app image; bounded marker scans over common native and high `0x7ffff...` bases were dry.
- Local final jail-stage emulation was blocked by Docker/jail tooling: multi-stage export failed with a Docker content digest error, and the jail runner failed seccomp init under Colima. Logged in `docs/ISSUES.md`.
- Codex attempt 02 extracted the app-stage runtime and measured the direct `afc_list` libc base as stable at `0x7fffff56f000`, but remote `system` probes at local-style bases still crashed after controlled token output.
- Codex attempt 02 also tried a bounded `printf` oracle: libc-`printf` base scans over `0x7fffff000000..0x7fffff590000` were dry, and a base-independent `free@GOT -> printf@plt` leak prototype crashed remotely without expanded format output.
- GPT attempt 01 did not recover the live flag offline. The archive contains only `SEKAI{REDACTED}`, omits the actual libimobiledevice shared library and final jail loader, and the local shim is only a verification harness for the heap/GOT primitive, not proof of the unknown final libc base.
- GPT attempt 02's alternative of poisoning an unresolved GOT slot such as `fwrite@GOT -> printf@plt` is blocked by cleanup: `strdup()` stores the forged GOT address in the returned list, and `print_names()`/`free_list()` later calls real `free()` on that non-heap pointer before any later `read` command can use the overwritten slot.
- GPT attempt 02 also rejected simple partial overwrites of resolved libc GOT entries: because the write primitive is `strdup()`, the trailing NUL clobbers the next byte unless the exploit supplies the full nonzero prefix of the absolute libc target pointer, which again requires the missing final libc base.
- GPT attempt 03 did not recover a non-redacted live flag: the archive still only contains `SEKAI{REDACTED}` and the offline-only constraint prevents testing the service. The new leak removes the previous unknown-libc-base blocker when the final runtime's libc base is stable across connections; if libc ASLR is randomized independently per connection, the next direction is a single-connection leak-then-stage ROP using the same heap and stack primitives.
- Codex attempt 03 fixed the live dual-stage harness packet numbering and corrected the shim to model real `this_len` parsing. The heap writes are live and direct `free@GOT -> system` self-verifies locally, but live guesses for Rosetta, qemu, native-common, core-map, and `0x7fffff590000..0x7fffff800000` bases were dry; one-byte `free@GOT` no-op/survival scan was also dry, likely because the remote enforces IBT/CET on raw `ret` targets.

- **Next-attempt (codex-04) FOCUS — the ENTIRE remaining problem is a single-connection remote libc leak to beat ASLR.** The patch/exploit chain is already built & sandbox-verified (`solve/attempt-codex-03/solve_dual_stage*.py`: `free@GOT -> system` runs `/readflag sekai ppp`). Do NOT re-derive or re-run blind base guesses — codex-01/03 EXHAUSTED Rosetta/qemu/native-common/core-map + bounded base bruteforce (all failed; `nc ppp.chals.sekai.team 1337`). The ONLY open task: find a primitive that LEAKS a libc/PIE address within one connection (e.g. an OOB read / uninitialized-mem disclosure / format-ish leak / partial-overwrite info-leak in the AFC protocol), use it to compute the real remote libc base, THEN drive the existing chain. Connecting to the challenge's own service is allowed; self-verify the flag round-trips before reporting.

- **REFSEARCH LEAD (in-connection libc leak — read these two refs).** Two workspace solves do exactly the leak you need within ONE connection, both via the GOT-patch primitive ppp already has:
  - `reference/pwn/watsonsfunhouse/solve/findings.md` — **GOT-patch → puts leak loop:** patch some `fn@GOT` that gets called with a controllable pointer arg to point at `puts@PLT`; the next call `fn(got['libcfn'])` prints a libc address → compute base in-connection, THEN run the existing `free@GOT→system` chain. ppp's whole mechanic is arbitrary GOT patching, so this transfers directly: find a call site in the AFC `read`/`fwrite` wrapper whose first arg is (or can be aimed at) a GOT slot, repoint its GOT entry to `puts@PLT`, read the leak. This beats remote ASLR without any base guessing.
  - `reference/pwn/read-me-a-book/writeup/archive/writeup.md` — **uninitialized/over-read stack disclosure (CWE-457):** matches the session's own hypothesis that the wrapper `read` copies AFC data into a stack buffer then `fwrite`s `got` bytes — if `got` > bytes actually received, the over-read spills uninitialized stack (saved libc/PIE return addrs). Confirm whether `got` (reported length) can exceed the received length to leak the tail of the stack frame.
