# Heap allocator  ·  3 points  ·  Reverse Engineering

## Challenge
RingZer0 practice challenge — **Reverse Engineering**, worth **3** points · author **NSEC 2015**. [Challenge page](https://ringzer0ctf.com/challenges/176) (login required).

> Download the file MD5 sum: 65d1703b26f89eabdd3f673bc2215777

## Handout
```
handout/
└── 65d1703b26f89eabdd3f673bc2215777.zip
```

## Analysis
- Codex attempt 01: The zip contains one unstripped ELF64, `IntelligentSoftware`. The visible `get_flag` path is a decoy; the real path is the second `.init_array` constructor `__libc_csu_ctor` at `0x4005b0`. It checks for `al == 0xcc` and, if forced, rewrites the banner with `FLAG-...`. Patching a copied binary branch at file offset `0x5d8` (`je` -> `jmp`) produces the candidate `FLAG-Allocating`, reproduced through the nonce verifier.
