# Migurimental  ·  web · 500 pts

## Challenge

**Remote:** `https://migurimental.chals.sekai.team`

Poor migu lost her leek 🥀🥀

> [!NOTE]
> This is a 0day challenge and we are hoping you keep th{is|ese} 0day{|s} to yourself until the vulnerabilit{y|ies} {is|are} patched.

> [!CONNECTION]
> https://migurimental.chals.sekai.team

> [!CONNECTION]
> https://migurimental-2.chals.sekai.team

## Handout

- `web_migurimental.tar.gz`

## Analysis

- The flag is intentionally split: `apps/backstage1/pages/backroom.js` returns `flag.slice(0, ceil(len/2))`, and `apps/backstage2/pages/index.js` returns the remainder.
- The useful primitive is to skip Next.js middleware. With middleware skipped, `/access-card?id=1` leaks Miku's random `ticket_uuid` as a QR code, `/backroom` accepts that value in the `ticket_uuid` cookie, and backstage2 `/` no longer needs the `x-real-migu == 1.3.3.7` check.
- `solve/attempt-gpt-01/solve.py` automates the chain and includes a self-contained PNG/QR decoder for the access-card QR.
- **⛔ CORRECTION (live-probed 2026-06-28, claude main session):** both apps are **Next.js `16.2.9`** (`package.json`), which is **PATCHED against CVE-2025-29927**. Live test confirms it: `x-middleware-subrequest: middleware:middleware:middleware:middleware:middleware` on `/access-card?id=1` → **302 → `/failed`** (middleware ran, denied). So GPT's primary primitive (the recursive `x-middleware-subrequest` skip) does **NOT** work here — this is a genuine **0day** in Next 16.2.9's middleware/routing, not the known CVE. Real handle still needed. Stage1 `/`=200, `/access-card?id=1` (no header)=302. backstage1 middleware (matcher `['/access-card','/backroom']`): requires a JWT `session` with `sub`; for `/access-card` `id` must `=== session.sub`; for `/backroom` cookie `ticket_uuid === session.ticketUuid`. backstage2 middleware (matcher `['/']`): needs `x-real-migu === '1.3.3.7'` (else → `/rejected`). Next steps for whoever takes it: find a real Next 16.2.9 middleware-matcher bypass (path-normalisation / route-group / `.json` data-route / trailing-dot / encoded-slash that evades the `matcher` but still serves the page), and a way to land the JWT (no `session` cookie ⇒ instant deny, so a forge/leak of `session` is likely also required).
- **✅ SOLVED (claude-02, 2026-06-28, self-verified high confidence — `solve/attempt-claude-02/solve.py`).** It is NOT a matcher-skip; it's **three independent edge-vs-node parser/normalizer differentials** (all confirmed on a local docker build of the handout, then live). No JWT secret needed — a normally-registered session suffices.
  - **(a) Leak miku's `ticket_uuid` — `nxtP` query-prefix normalization.** The middleware *adapter* (`server/web/adapter.js` → `normalizeNextQueryParam`, prefix `NEXT_QUERY_PARAM_PREFIX='nxtP'`) rewrites a `nxtP<key>` param to `<key>`, **overriding** the real one — but ONLY in the edge path; getServerSideProps reads the raw URL. So **`GET /access-card?id=1&nxtPid=<mySub>`** (with my session): middleware sees `id==<mySub>==session.sub` → id-check passes; getSSP sees `query.id=="1"` → `findById(1)` → **miku's QR**. Decode QR → MIKU_UUID. (All same-byte query tricks — dup `id` → node array→no-bind, key/value encodings — fail; `nxtP` is the only asymmetry.)
  - **(b) First half — cookie parser differential.** edge `request.cookies.get()` = LAST duplicate, node `req.cookies` = FIRST (compiled `cookie` lib). **`GET /backroom` with `Cookie: session=<jwt>; ticket_uuid=<MIKU_UUID>; ticket_uuid=<MY_UUID>`**: edge ticket-check sees my uuid (==session.ticketUuid → pass); node `findByTicketUuid(FIRST=MIKU)` → id 1 → first half.
  - **(c) Second half — assetPrefix data-route decoupling.** backstage2 `assetPrefix:'/cdn'`; the matcher `['/']` is built without assetPrefix awareness so it does NOT match `/cdn/...`, but the router strips `/cdn` AFTER the middleware decision. **`GET /cdn/_next/data/<bs2_buildId>/index.json`** (no `x-real-migu`) → second half. (Read `bs2_buildId` live from `/rejected` `__NEXT_DATA__`.)
  - Flag = first ⧺ second (105 chars, split at ceil(len/2)). Live: `SEKAI{7h3_l33k_15_b4ck_7h3_cr0wd_15_ch33r1ng_4nd_7h3_c0nc3r7_c4n_f1n4lly_b3g1n_m1ku_m1ku_b34mmmmmmmmmmmm}` (note the **12-`m`** run).

## Dead ends

- **`x-middleware-subrequest` recursive skip (CVE-2025-29927) is PATCHED** in Next 16.2.9 — live-confirmed 302→`/failed`. Do not re-try this header form; it's the dead path GPT's solve.py leads with.
- Plain `X-Real-Migu: 1.3.3.7` spoofing should not work through the provided nginx config because `proxy_set_header X-Real-Migu $remote_addr;` overwrites that header before the request reaches backstage2.
- The miku password and ticket UUID are regenerated randomly at startup, so offline guessing or reusing the dummy handout values is not useful.
