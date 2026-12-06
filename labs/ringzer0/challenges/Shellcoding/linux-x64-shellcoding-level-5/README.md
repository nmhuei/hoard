# Linux x64 shellcoding level 5  ·  10 points  ·  Shellcoding

## Challenge
RingZer0 practice challenge — **Shellcoding**, worth **10** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/133) (login required).

> Execute your shellcode User: level5 Password: level4 flag ssh challenges.ringzer0ctf.com port 10127

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10127

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `attempt-codex-01`: Candidate flag recovered and locally reproduced: `FLAG-5ieX3wF1IQ1nZR3X7813I56AZw`. The working payload avoids level5 bad chars by using pure `int 0x80` i386 ABI syscalls: `mmap2` a low memory page, read `/home/level5/level5.flag` into it, then `open`/`read`/`write`.

## Dead ends
- Direct x64 shellcode and self-modifying x64 decoders are poor lanes here: the filter bans `syscall`, REX/push/pop ranges, and the accepted self-patching payload faulted before it could read the path.
