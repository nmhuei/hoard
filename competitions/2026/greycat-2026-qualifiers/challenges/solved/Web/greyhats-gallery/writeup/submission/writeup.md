# Greyhats Gallery  (Web — 993)

**Flag:** `grey{n0_5571_n0_pr0bl3m_(h0p3fully)_57djwlp5mdnduwpfnh5hdh5jdjdn_75e3009f9c931251_26d7e1ff-dfee-4a6d-a864-9f2fe4cdabc7}`

## 1. Solve script
- `exploit.py` — full chain: plants `uploads/<n>.png -> /proc/self/fd/<write_fd>` via two-stage zip symlink, then multer-writes a libuv signal-pipe ROP payload to crash/pivot Node, execve's a `/bin/sh` that dumps the flag to a BMP, and polls `/photos/<n>.bmp` to recover it. Includes a `--discover-fds` preflight that reads `/proc/self/fdinfo/*` over the LFI to find the signal-pipe fd pair.
- `zipkit.py` — helper for crafting Unix-symlink zip entries (`external_attr=(0o120777)<<16`, `create_system=3`) used by the symlink-traversal write primitive.

## 2. TL;DR — vulnerability & solution
Every web path is sealed: backdoored EJS allows only 3 templates to execute and blocks LFI of any "grey" content, the flag name is 80-bit random with no listing, and there's no proto-pollution or writable require path. The break is binary: a two-stage zip symlink write plants `uploads/x.png -> /proc/self/fd/N`, and multer's diskStorage (running as the Node process) follows it, writing raw bytes to Node's libuv signal pipe. That triggers the libuv signal-pipe ROP (no-PIE, unstripped Node 24.15.0) → execve dumps the flag prefixed with `BM` into a BMP, served via `/photos/*`.

## 3. Model & time
Solved with **Codex (GPT-5)** — ~45 minutes total.

## 4. Steering / prompts (chain-of-thought)
- "Re-verify every web dead-end live — LFI, template injection, proto-pollution, module hijack, flag-name leak — before we accept this is unsolvable at the web layer." (Claude confirmed all walls hold.)
- "The node binary is no-PIE and unstripped (`uv__signal_event`, `uv_signal_start` present) — stop fighting the web filters and treat the Node process itself as the target."
- "We need attacker bytes to reach a Node fd. unzip is a child process and can't; does multer's diskStorage write as the node process and follow symlinks? If so, symlink an upload at `/proc/self/fd/N`."
- "Don't hardcode fd 17 from the Rosetta box — the remote container differs. Add a `--discover-fds` preflight over `/proc/self/fdinfo/*` and identify the pipe by matching inodes before firing the single ROP." (remote was 10/11.)
- "Exfil with no outbound net: prepend `BM` to the flag so it passes the `/photos/*` magic-byte gate, and re-exec the server so the instance stays up for the fetch."
