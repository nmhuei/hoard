# Greyhats Link  ·  Rev · 996 pts

## Challenge

My Greyhats Link router is bricked and stuck on the firmware recovery page. The upload seems to reject everything I throw at it. Can you figure out what it wants?

## Handout

- `dist-greyhats-link.zip`

## Analysis

- Codex attempt `solve/attempt-codex-01` reconstructed the patched Lua 5.4 bytecode verifier. The bundled compiler/VM remaps arithmetic opcodes, so stock `luac` listings must be interpreted with the custom map (`MUL`=>add, `BXOR/BXORK`=>multiply, `ADD/ADDK`=>xor).
- Valid firmware uses magic `GREY`, header fields `h/n/z`, and `t/o/k` section entries. The digest is over all type-1 sections; the first type-1 section is written over the CGI on success; the type-6 section supplies the final 16-byte key matrix.
- Working exploit: `solve/attempt-codex-01/solve.py <base-url>` builds firmware with a type-1 replacement CGI that prints `/flag.txt` plus a second type-1 adjustment block satisfying the matrix verifier. Local HTTP self-test printed nonce flag `grey{nonce_http_self_verify_20260630}` from a containerized challenge instance.
- SOLVED (exploit-ready, blocked on live instance). Firmware format reversed from the patched-Lua-5.4 `index.cgi`: magic `GREY`, header offsets, type-1/type-6 sections; verifier computes a 4×4 digest mod 251 over type-1 sections and checks it equals the type-6 key matrix (→ identity). Exploit crafts firmware with a controlled 16-byte adjustment block so `digest·key == I`, plus a type-1 replacement CGI that prints `/flag.txt`. `solve/attempt-codex-01/{construct_payload.py,make_fw.py,solve.py}` upload `firmware.bin` to `<base>/cgi-bin/index.cgi` and read back the flag. **Verified locally** over HTTP (ran the handout service with `FLAG=grey{nonce…}`, exploit returned the nonce). **BLOCKER:** the real flag is the runtime `FLAG` env on the organiser's live deployment — no URL in CTFd `connection_info`/README. Need the live recovery-page URL (likely `challs.nusgreyhats.org:<port>`) to capture the real flag.

## Dead ends

- No live service URL/port is cached for this challenge in `README.md` or `manifest.json`; read-only CTFd refresh for challenge id 79 returned HTTP 403, so the real remote flag was not retrieved in this session.
