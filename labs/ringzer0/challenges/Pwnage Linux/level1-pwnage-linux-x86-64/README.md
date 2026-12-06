# Level1 Pwnage Linux x86_64  ·  3 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **3** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/165) (login required).

> User: x64_user Password: rztpwnx64 ssh challenges.ringzer0ctf.com port 10165

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10165

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 solved via the provided SSH account. `/Challenges/level1` is SUID `chal1`; `/Challenges/Flags/level1.flag` is the readable target under that effective user.
- The binary is an amd64 non-PIE executable with no canary and an executable stack. `main` copies `argv[1]` with `strcpy` into a 0x400-byte stack buffer; saved RIP is at offset 0x408.
- ASLR is disabled on the challenge host, so a NUL-free payload with a 6-byte partial return overwrite to stack address `0x7fffffffec80` lands in the NOP sled and runs shellcode that prints the flag.
- Candidate flag, nonce-reproduced locally through the challenge service: `FLAG-7I4rMu7UNA8663700Dgi3a19c3892u6k`.

## Dead ends
- GDB could not insert a breakpoint into the SUID challenge binary (`Cannot access memory at address 0x40058d`), so the solve used static frame analysis plus a bounded stack-address search instead.
