# Hey Chuck where is the flag?  ·  2 points  ·  Forensics

## Challenge
RingZer0 practice challenge — **Forensics**, worth **2** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/44) (login required).

> Download the file MD5 sum: a26a10853f9d170feba6ab9b627ad156

## Handout
```
handout/
└── a26a10853f9d170feba6ab9b627ad156.zip
```

## Analysis
- `attempt-codex-01`: The zip contains a single pcapng. HTTP reconstruction shows normal browsing to `www.chucknorrisfacts.fr` plus a planted internal request `GET /askldj3lkj234.php` to `10.0.85.10`.
- The internal response says `Content-Encoding: gzip`, but the body is zlib-compressed. Decompressing it yields `Hey this is a flag FLAG-GehFMsqCeNvof5szVpB2Dmjx`.
- Reproducer: `solve/attempt-codex-01/solve.py` parses the handout zip and pcapng from scratch and prints the candidate flag. Nonce-gate reproduction passed.

## Dead ends
- Raw archive strings and broad HTTP/page text searches did not contain a direct `FLAG-` string; the flag is inside the compressed internal PHP response.
