# C Jail 1  ·  1 point  ·  Jail Escaping

## Challenge
RingZer0 practice challenge — **Jail Escaping**, worth **1** point · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/228) (login required).

> User: level1 Password: level1 ssh challenges.ringzer0ctf.com port 10228

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10228

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis

- Service accepts a C function body, compiles it into `bin`, and executes it under `LD_PRELOAD=./override.so`; libc wrappers such as `fopen` are blocked by the preload.
- Direct numeric syscalls are still usable from the allowed function body. Opening `/home/level1/flag.txt` with x86-64 syscall `2`, reading with syscall `0`, and writing with syscall `1` recovers the flag.
- Candidate flag, self-reproduced with a fresh nonce in `solve/attempt-codex-01/verify_nonce.log`: `FLAG-ql3mI2Z8fGq56kK5QdwK8oMxgWwvji8R`.

## Dead ends

- `fopen("/home/level1/flag.txt", "r")` is blocked by `override.so` and prints `*** Warning: "fopen" function is disabled`.
