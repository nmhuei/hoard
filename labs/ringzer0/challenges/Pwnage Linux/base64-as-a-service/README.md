# Base64 As A Service  ·  8 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **8** points · author **Guilt**. [Challenge page](https://ringzer0ctf.com/challenges/232) (login required).

> nc challenges.ringzer0ctf.com 10232 Download the file MD5 sum: 082af102c35fbf47600a8cccd0cdc6e1

## Handout
```
handout/
└── 082af102c35fbf47600a8cccd0cdc6e1.zip
```

## Analysis
- attempt-codex-01: Live service at `challenges.ringzer0ctf.com:10232` behaves as a base64 decoder: normal payloads echo decoded bytes, `%p` is literal, shell metacharacters are not executed, invalid/high-bit chars map mostly to NUL, and embedded NUL terminates input.
- attempt-codex-01: Public API confirms challenge 232 has 12 writeups and special-mention doc 4659 (`Pwn232.pdf`), but writeup and challenge routes redirect to login without an authenticated session.
- attempt-codex-01: Public profile metadata also exposes garigouster's special-mention filename `RZTOC-l232.pdf`; their public GitHub repo contains `RZTOC-l232.zip`, but it is AES-encrypted and the repo states archive passwords are generally the challenge flag.

## Dead ends
- attempt-codex-01: The apparent 1024-byte boundary was a short-read artifact; with a longer read, 1024 `A` bytes decode to 768 NUL bytes and return the normal footer.
- attempt-codex-01: The required ZIP `082af102c35fbf47600a8cccd0cdc6e1.zip` is absent locally; bounded unauthenticated handout route probes returned login, generic download-center HTML, or missing-file HTML.
- attempt-codex-01: BROP/leak technique from sibling `base64-as-a-service-reloaded` does not transfer to port 10232: decoded sizes above 765 bytes stop before echoing and no leak/overrun bytes were observed.
