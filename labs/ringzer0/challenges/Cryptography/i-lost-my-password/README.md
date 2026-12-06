# I Lost my password  ·  3 points  ·  Cryptography

## Challenge
RingZer0 practice challenge — **Cryptography**, worth **3** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/51) (login required).

> Download the file MD5 sum: 329d7767b42f3d8e9f498e98fbabc83c

## Handout
```
handout/
└── 329d7767b42f3d8e9f498e98fbabc83c.zip
```

## Analysis
- Codex attempt 01: local `handout/` was empty. Read-only public route probing for challenge 51 and checksum `329d7767b42f3d8e9f498e98fbabc83c` hit only login redirects/download-center shells; Chrome authenticated intake was unavailable because the Codex Chrome extension backend was not reachable.
- Codex attempt 01: public writeups identify the missing handout as a Windows GPO policy tree with `Groups.xml` containing GPP `cpassword="PCXrmCkYWyRRx3bf+zqEydW9/trbFToMDx6fAvmeCDw"`. Local script `solve/attempt-codex-01/solve_gpp_cpassword.py` decrypts this with the published MS-GPPREF AES key to `LocalRoot!`.
- Codex attempt 01: `verify_flag` nonce gate reproduced `LocalRoot!` with nonce `VERIFY-ilostpass-mcp-20260703-002`; reported as low-confidence candidate because it is the RingZer0 validation answer rather than a `FLAG-*` string from the logged-in page.

## Dead ends
- Public unauthenticated handout download routes did not expose the ZIP; need an authenticated browser/plugin session to recover the original handout if exact archive provenance is required.
