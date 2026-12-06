# elite ball knowledge  ·  Pwn

## Challenge
> Elite ball knowledge is knowing how to solve this challenge.

`nc challs.nusgreyhats.org 32267`

## Handout
```
handout/
├── Dockerfile
├── elite_ball_knowledge
└── flag.txt
```

## Analysis
- x86-64 static binary; `Dockerfile` uses pwn.red/jail, Ubuntu 22.04, flag at `/srv/app/flag.txt`; dummy `flag.txt` in handout
- fgets BOF offset 24, no canary — simple stack smash entry
- seccomp blocklist 0–335, allowlist ≥336 → io_uring syscalls (425/426/437) are the only ORW path
- CET (SHSTK+IBT) on: must use legit call targets, not arbitrary ROP; no PIE (base 0x400000)
- Redeployed on a newer host (kernel ≥6.5); original `challs.nusgreyhats.org:32267` port was closed during initial attempts

## Dead ends
- `io_uring_setup` with `IORING_SETUP_NO_MMAP` on kernel <6.5 fast-closes the ring fd — original host was too old; needed redeployment
- `IOSQE_IO_LINK` (4) severs on short read → `WRITE` gets `-ECANCELED`; must use `IOSQE_IO_HARDLINK` (8)
- x32 `write` and `int 0x80` probes: no output on remote
- `IORING_SETUP_NO_SQARRAY` path needs kernel ≥6.6 and also zeroed `sq_ring_mask` — abandoned
- `/srv/app/flag.txt` via `openat2` fails; `/app/flag.txt` and `flag.txt` (relative) work
- Local validation infeasible on Apple Silicon: Rosetta ENOSYSes `openat2`/`io_uring`; qemu-user also non-functional for this static x86_64 binary
