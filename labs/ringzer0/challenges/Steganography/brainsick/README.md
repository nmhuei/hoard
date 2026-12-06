# Brainsick  ·  2 points  ·  Steganography

## Challenge
RingZer0 practice challenge — **Steganography**, worth **2** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/122) (login required).

> Download the file MD5 sum: fbeaf2dcc012234eca5aa389cf0edf89

## Handout
```
handout/
└── fbeaf2dcc012234eca5aa389cf0edf89.zip
```

## Analysis
- Codex attempt 01: the ZIP extracts to a visible cover GIF. A GIF block scan shows a complete RAR archive appended after the GIF trailer at byte offset `78301`.
- Extracting the appended RAR with full `unrar` reveals `flag.gif`; comparing it with the cover GIF isolates the overlaid text at bbox `(129, 143, 280, 159)`.
- Candidate flag, reproduced by `solve/attempt-codex-01/solve.py` with nonce-gated reruns: `FLAG-ThZK4s83uOh9xA`.

## Dead ends
- `7z` and `unrar-free` can list the appended RAR but cannot decompress its RAR method; use the full `unrar` package inside the sandbox.
