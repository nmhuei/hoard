# Level3 Pwnage Linux x86_64  ·  7 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **7** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/167) (login required).

> User: x64_user Password: rztpwnx64 ssh challenges.ringzer0ctf.com port 10167

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10167

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `attempt-codex-01`: SSH recon found `/Challenges/level3` SUID `chal3` and `/Challenges/Flags/level3.flag` mode `0400` owner `chal3`.
- `/Challenges/level3` is a non-PIE amd64 binary with no canary and NX; `main` copies `argv[1]` into a 1024-byte stack buffer with `strcpy`.
- Remote ASLR is disabled, with libc fixed at `0x7ffff7dd2000`; a 1032-byte overflow plus 6-byte partial RIP overwrite to one-gadget `0x7ffff7eb5b01` yields a `chal3` shell over the inherited SSH channel.
- Self-verified candidate: `FLAG-AnzZGDgLFyk8AiPLDSGVG2CBAxnWBHtz` reproduced by `verify_flag` with nonce `RZL3-20260703-0024`.

## Dead ends
- SFTP download of remote libc hung on this target; stdout/base64 fetch worked and provided libc for `one_gadget`.
