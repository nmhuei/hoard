# Just another useless service  ·  8 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **8** points · author **NSEC 2015**. [Challenge page](https://ringzer0ctf.com/challenges/183) (login required).

> User: pwnage_x86_64 Password: m86e99Q230W701L Bin: chal_sploit02 ssh pwnage_x86_64@challenges.ringzer0ctf.com on port 10183

Connect / go to:
- https://ringzer0ctf.com/ssh://pwnage_x86_64@challenges.ringzer0ctf.com:10183

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `chal_sploit02` is SUID/SGID `chal_sploit02` and the flag file is `./flags/chal_sploit02.txt`, mode `400`, owner `chal_sploit02`.
- The binary is a TCP server; default port string is `4444`, but it accepts an argv port. Packets must start with magic `NME `; command word at offset `0x1c` dispatches `0x43` to `debug_func`.
- `debug_func` accepts packets where byte `4` + byte `5` equals `0x91`. If word `0x1e != 1`, it runs `system("strace ps aux")` as the SUID user. PATH hijack with `/tmp/strace` mode `755` prints the flag.
- Candidate flag captured and nonce-reproduced by Codex attempt 01: `FLAG-daHLy3dXSvJorfSfbFQsargFAVcqELlV`.

## Dead ends
- Remote account blocks some root-owned utilities (`/usr/bin/mkdir`, `/usr/bin/sleep`, `/usr/bin/strings`), so exploit setup should avoid them; `/tmp` writes, `/bin/chmod`, `/bin/cat`, Python, and shell builtins work.
- `/tmp/strace` mode `700` fails because the SUID process executes as `chal_sploit02`; use mode `755`.
