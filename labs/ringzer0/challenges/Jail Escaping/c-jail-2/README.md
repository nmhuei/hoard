# C Jail 2  ·  2 points  ·  Jail Escaping

## Challenge
RingZer0 practice challenge — **Jail Escaping**, worth **2** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/229) (login required).

> User: level2 Password is the previous jail challenge flag ssh challenges.ringzer0ctf.com port 10229

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10229

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- attempt-codex-01: C Jail 2 depends on C Jail 1's flag as the SSH password. Derived it inline from C Jail 1 using a simple `open`/`read` payload: `FLAG-ql3mI2Z8fGq56kK5QdwK8oMxgWwvji8R`.
- Level 2 runs submitted C code under `LD_PRELOAD=./override.so`; wrapper disables normal `open`, `read`, and `fopen` paths.
- Working bypass is direct libc `syscall()` with x86_64 syscall numbers: `syscall(2, "/home/level2/flag.txt", 0)`, then `syscall(0, fd, buf, len)`, then `syscall(1, 1, buf, n)`.
- Candidate flag reproduced in fresh service run with nonce: `FLAG-0416ewrN2o058901Aqf4w9hsyH0dfqzd`.

## Dead ends
- `open`/`read` payload fails on Level 2 because the preload disables those functions.
- `fopen`/`fgets` payload also fails because `fopen` is disabled.
