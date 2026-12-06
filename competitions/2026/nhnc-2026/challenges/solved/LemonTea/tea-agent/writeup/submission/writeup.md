# Tea-agent — LemonTea

**Flag:** `NHNC{N0_W4y_Y0u_pwn_m1ne_4gent_Y0r_are_th3_G0d_0f_4gent_S3curity_6c64194eb01b4903a644906284813bc2}`

## 1. Solve script

`writeup/submission/solve/solve.py` — connects to the per-team instance
(`nc <host> <port>`, obtained by launching an instance from the
CTF-Instancer at `http://160.30.99.189:8101/`), sends menu choice `2`, pastes
an MCP config JSON carrying the injection payload, terminates with `EOF`,
then extracts the flag from the `[agent] MCP stdout:` block. It is a
faithful reconstruction of the winning run (the original attempt folder was
lost before curation) — see the script's own docstring and the Archive
Writeup for exactly what is reconstructed vs. corroborated by surviving
recon artifacts.

## 2. TL;DR (≤100 words)

The "Tea Agent" terminal UI lets you upload an MCP-server config, but locks
`command` to one approved binary (`/app/mcp_memory`). Each `args[i]` is
validated by shape ("looks like `--name=value`", no whitespace, no
denylisted command words) rather than by what the full concatenated string
means once handed to a shell. `--profile=guest;head</flag;#` passes
validation (no spaces, no blacklisted word — `head` instead of `cat`) but
still runs as `mcp_memory --profile=guest ; head </flag ; #…` under the
hood, leaking `/flag` through the MCP server's stdout that the agent echoes
back.

## 3. Model + time

Solved by the `codex` harness across several attempts (per-attempt folders
`solve/attempt-codex-01..04` in this challenge's history plus the winning,
since-deleted `attempt-codex-03`); recon/dead-end work (path-traversal
fuzzing of the `recall` tool, arg-shape probing) is preserved in
`solve/attempt-codex-04/`. Rough wall-clock: on the order of a few solve
sessions (T1 tier) across recon + the winning injection attempt.

## 4. Steering / prompts

No unusual human steering beyond the standard workspace solve loop; the key
turn was recognizing the "rejected config: args must look like long
options" error message as a shape/character-class check rather than a true
shell-safety check, and then hunting for a coreutil synonym (`head`) plus a
whitespace-free redirection form (`</flag` with no space) to slip past both
the shape rule and the word denylist.
