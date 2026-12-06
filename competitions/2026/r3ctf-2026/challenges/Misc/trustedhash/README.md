# trustedhash  ·  Misc

## Challenge

_ret2shell challenge id `17` · game 1 · score 1000 (initial 1000, decay 30, min 100)_
_Category inferred (R3CTF does not disclose categories) — organiser label unknown; discipline set at solve time._

### trustedhash

The machine is yours, but the trust is not.

You are given full control of a Linux VM. A remote checker periodically sends the flag into your VM and expects it to return the correct SHA-256 hash through a trusted flow.

Can you recover the flag without breaking the checker’s trust?

## Handout

`challenge.zip` → `trusted_hash_kmod/` (Linux kernel module: cmd.c/tpm.c/dev.c), `trusted_hash_agent/` (Rust) + attester + nix Dockerfile. Kernel/TPM trusted-flow challenge; you get full VM control.

**Remote:** spin up via `POST /api/game/1/challenge/17/instance`, then `GET /api/game/1/instance` → `exposed_ports[].address`. See comp README 'ret2shell API map'.

## Analysis

- Codex attempt 01 confirmed the trusted path: checker encrypts `CTF_FLAG` to a TPM-created decrypt key; kernel module decrypts and returns only `sha256(flag)`. Observed live hash `ee29ed444bed70d8ca7dc173e8fa9e04f1de2369d732411880110a3fed7e2584`; exact public hash search had no hit.
- Best remaining solve direction is VM-side plaintext capture during `trusted_hash()` before `kfree_sensitive(plaintext)`, especially at the `__sha256_update(ctx, plaintext, plaintext_size)` call.

## Dead ends

- Codex attempt 01: `/proc/kcore` blocked by lockdown; tracefs mounted but exposed no kprobe events; debugfs unavailable; unsigned helper module loading rejected by lockdown; BPF kprobe/perf-event programs using `bpf_probe_read_kernel`/`bpf_probe_read` rejected by verifier/policy.
- Codex attempt 01: VM-side Nix/tool experiment corrupted enough userland store paths that `nix`/`tpm2-tools` began failing on missing/truncated shared libraries; use a fresh VM before further TPM-tools experiments.

