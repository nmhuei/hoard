# Kernel introduction  ·  3 points  ·  Reverse Engineering

## Challenge
RingZer0 practice challenge — **Reverse Engineering**, worth **3** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/72) (login required).

> Build on 3.2.0-4-amd64 #1 SMP Debian 3.2.51-1 x86_64 GNU/Linux kernel Download the file MD5 sum: 866b7dce427d6bdc929dad0b886c12a2

## Handout
```
handout/
└── 866b7dce427d6bdc929dad0b886c12a2.zip
```

## Analysis
- `attempt-codex-01`: the zip contains a symbolized x86-64 Linux kernel module. `init_module` derives key `0x01b6249f` from the leading decimal digits in `.rodata.str1.1`, XORs the encoded bytes at `.rodata.str1.1+0xbe` with that key cyclically, and prints the decoded flag via `printk`.
- Candidate recovered and nonce-reproduced from the handout: `FLAG-zIv78662C27a35R6375HW8RJ5364`. RingZer0 submission remains human-only.

## Dead ends
- None for this attempt; static rodata/disassembly was sufficient.
