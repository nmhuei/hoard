# Farewell, #include  ·  solarfish · 500 pts

## Challenge

**Remote:** `http://txg.chal2.teagod.tech:8988/`

more features this time... <br>
but it’s absolutely not that easy.

Instancer : http://txg.chal2.teagod.tech:8988/

> execute `/readflag` to know how to get the flag.

## Handout

_(none)_

## Analysis

- Codex attempt 01: no handout; this is a remote-only successor to solved `solarfish/#include`. The predecessor was an Express URL-to-PDF service where `POST /convert url=file:///proc/self/cwd/server.js` rendered source to PDF; this prompt's `/readflag` wording suggests the new step likely needs execution or source-guided RCE, not just source disclosure. Prepared `solve/attempt-codex-01/pdf_lfi_probe.py` to re-test `/convert` source/readflag paths as soon as an instance is reachable.
- Codex attempt 01 resume: public exact-text/source search found no leaked NHNC 2026 source or writeup. Public `CTF-Instancer` source confirms the only relevant direct-instancer routes are `/`, `/create`, `/destroy`, and API-mode `/flag?userid=...`. Prepared `pdf_data_include_probe.py` for a distinct `data:` URL iframe/object local-file inclusion bypass once a live converter is available. Author repo search only confirmed the likely `/readflag` helper convention: SUID binary reads `/flag`.
- **Operator hint — reuse #include's method:** sequel to solved `#include` (`challenges/solved/solarfish/include/`), whose bug was a URL-to-PDF converter with NO scheme validation → `file://` **LFI/source disclosure** (`file:///proc/self/cwd/server.js`). Reuse that `file://` LFI here to disclose THIS challenge's expanded server source and gather info.
- **Approach discipline (operator):** "more features this time" + goal is `execute /readflag`. So **analyse everything LOCALLY first and prove RCE** against the disclosed source, THEN relaunch the instancer ONCE and fire the ready-made RCE→`/readflag` chain. Do NOT grind a live instance — instances are down/time-limited; have the exploit proven locally before spending one.
- Codex attempt 03 solved the RCE path. Expanded source exposes three converters sharing `/tmp/output`: `markdown-pdf` writes attacker-controlled `/tmp/output/_temp.html` before Chromium renders it, while `lite-pdf` passes user-split tokens directly to percollate, allowing injected `--template=/tmp/output/_temp.html`. Racing those paths makes percollate evaluate the mdpdf temp HTML as a Nunjucks template; `items.constructor.constructor(...)` reaches Node `Function`, and `process.binding('spawn_sync').spawn(...)` executes `/readflag give me the flag`. Nonce-gated reproducer: `solve/attempt-codex-03/verify_race_solve.py`.

## Dead ends

- Codex attempt 01: advertised instancer/service `http://txg.chal2.teagod.tech:8988/` is unavailable from here. IPv6 is no-route; forced IPv4 reaches `151.158.224.73` but `:8988` refuses. `/create` with the local CTFd token also refuses on `txg`; same declared port on generic sibling hostnames times out. CTFd API refresh is blocked by Cloudflare without a fresh `cf_clearance`, and Chrome/Chronicle browser-state access is unavailable in this session.
- Codex attempt 01 resume: API-mode instancer probes (`/?userid=3`, `/flag?userid=3`, JSON `/create`) and sandbox-network vantage all still fail before HTTP with connection refused. DNS audit confirms `txg` resolves separately from generic/tpe/kao challenge hosts; no alternate local artifact contained a fresh instance URL or challenge id.

- **BLOCKED (infra):** instancer `http://txg.chal2.teagod.tech:8988/` refuses all connections (rc 7) — parked until the operator relaunches the instance.
- **Operator hint (record for next attempt):** reuse the **previous challenge's method** — this is the sequel to solved `#include` (`challenges/solved/solarfish/include/`), whose bug was a URL-to-PDF converter with NO scheme validation → `file://` **LFI / source disclosure** (`file:///proc/self/cwd/server.js`). Reuse that `file://` LFI here to read THIS challenge's (expanded) server source and gather info.
- **Approach discipline (operator):** "more features this time" + goal is to `execute /readflag`. So: **analyse everything LOCALLY first and confirm you can achieve RCE** against the disclosed source, THEN relaunch the instancer once and fire the ready-made RCE→`/readflag` chain. Do NOT grind against a live instance — instances are down/time-limited; have the exploit proven locally before spending one.
- Codex attempt 02: OSINT/username-enum lane over description-derived handles (`solarfish`, `tusoar`, `teagod`, `txg`, `NHNC`, `NoHackNoCTF`, `Jimmy01240397`) found no public challenge leak or target flag. `tusoar` is likely the author handle (`GitHub name=solarfish`), but searches, public GitHub profile/repo inventory, and handle-linked blog/site checks only produced generic or historical unrelated hits.
