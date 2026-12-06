# #include  ·  solarfish · 500 pts

## Challenge

**Remote:** `http://txg.chal2.teagod.tech:8722/`

Yet another PDF converter. easy enough, right?

http://txg.chal2.teagod.tech:8722/

> flag in source code.

## Handout

_(none)_

## Analysis

- Codex attempt 01: service is an Express-style URL-to-PDF renderer with `POST /convert` taking `url=`. Empty form returns `400 missing url`; non-http schemes (`file://`, `gopher://`, `ftp://`) were not rejected before renderer handoff and instead timed out, suggesting missing backend scheme validation and a likely local-file/source-disclosure lane once the instance is reachable.
- Codex attempt 01 solve: `POST /convert` accepts `file:///proc/self/cwd/server.js` and renders it to PDF. The source shows `html-pdf-node.generatePdf({ url })`; the only local-file guard rejects directories, not files. Extracting the PDF text reveals `NHNC{Well_done!_stay_tuned_for_the_next_challenge.}`; nonce-verified with `verify_solve.py`.

## Dead ends

- Codex attempt 01: same-origin/loopback conversions and likely local source paths (`/app/*.js`, `/usr/src/app/*.js`, `/proc/self/cwd/*.js`) produced no PDF before the service became unreachable from here (`151.158.224.73:8722` connect timeout; IPv6 no route).
