# Mango  ·  whale120 · 500 pts

## Challenge

**Remote:** `https://nhnc-whale.whale-tw.com/`

MangoDB!  
**Make sure you already local solved the challenge then go to the instancer**   
Instancer available via: [https://nhnc-whale.whale-tw.com/](https://nhnc-whale.whale-tw.com/)

## Handout

- `dist.zip`

## Analysis

- **Vuln = MongoDB ObjectId predictability.** Per round, records insert as `[staffRecord, ...innerDocs, publicRecordDoc]`; the public id is shown and `admin_id = public_id - (innerCount + 1)` with `innerCount ∈ 100..520` → only 421 candidate admin ids. GraphQL's limit is per-HTTP-request not per-field, so one aliased query (`r0:record(id:…){hit} r1:…`) tests all 421 at once.
- **Local solver** (`solve/attempt-gpt-01/mangodb_solve_local.js`): run inside the web netns to reach internal GraphQL `127.0.0.1:3001`; returns the **placeholder `NHNC{TEST_ME}`**, not the real flag.
- **Real flag = bot path** (`solve/attempt-gpt-01/mangodb_attack.html`): internal GraphQL is only reachable by the bot and `hit` isn't readable cross-origin → recover it with a **connection-pool timing side-channel** (saturate the 6-socket per-host cap with 8 popup document-POSTs of the aliased query, time a `/probe` queued behind them; admin-containing subset is slower), binary-search 421→1, submit. Host the page, submit its URL to `/api/bot` on the LIVE instance (`https://nhnc-whale.whale-tw.com/`). Self-verify the real `NHNC{...}` via verify_flag.

## Dead ends

- attempt-codex-02: visual/LSB-plane over `dist.zip` (no images) and prior instancer logo (`_logo.png.body`) with bitplanes, alpha/visible masks, row/column/serpentine orders, 1-2 LSB extraction, PNG chunk/zlib/trailing-data probe, plus passive container carving; no real flag, only the known placeholder `NHNC{TEST_ME}` and prose placeholder `NHNC{...}`.
- attempt-codex-03: gated/pre-opened bot timing payloads (`gated_timing_server.py`, `fast_timing_server.py`) confirmed the GraphQL connection-pool signal and safely avoided wrong submits, but both live classifiers lost reliable separation in the small-candidate tail; final confidence gates rejected the round-1 candidate before `/api/round/submit`.
- attempt-codex-06: fixed-inner local tests closed paired-control binary timing, coarse-to-fine bin scan, and 8-popup multi-probe variants. Instrumented server logs proved admin GraphQL requests reach `signRecord`, but attacker-visible GET/POST/multi-probe timings return before or independently of the queued signer work, producing wrong local candidates even when the true admin id is known.
- attempt-codex-07: closed new non-threshold observables locally: cross-origin `javascript:` popup exfil is blocked/severed by COOP before GraphQL JSON can be read; public app has no same-origin injection; bot loopback scan found no WebDriver/geckodriver control port; `/api/round/start` latency/`createdAt` predicts hidden `innerCount` too poorly (about 100-candidate MAE); iframe form POSTs fail the GraphQL gate because `Sec-Fetch-Dest` is `iframe`, not `document`; browser jank max-gap is noisy/false-negative; `<script src>` same-host sentinel is inverted/unstable; Firefox memory measurement is unsupported; combined public ObjectId-gap + start-latency Bayesian inference recovered exact `innerCount` only `1/200` locally; legacy `Window.find()`/selection APIs throw or return null after COOP severs the GraphQL popup; `view-source:` form actions throw before reaching GraphQL and leave `queriesLeft` unchanged.
- attempt-codex-08: query-count/public-state variants are locally tempting but not live-safe. Drained `queriesLeft` binary search with `dup=8, burst=8` solved one fixed-inner local round and submitted only the placeholder, but live large-group `/api/state` returned after all GraphQL requests had already reached `loadGraphqlContext`, erasing the transient count signal and causing a wrong round-1 submit. Follow-up exact-six public-state socket timing and high-dup small-chunk count scans both failed on fixed-inner local tests.
- attempt-codex-09: durable popup-cancel count is a real local primitive (`burst=12` overflow document POSTs, close queued popups; miss consumes 12, known-admin singleton consumes 4-9 after drain). A chunk-first local solver recovered the fixed-inner placeholder. Live v1 false-positived and submitted wrong; patched v2 confirmed chunks before submit but was killed before round-1 singleton confirmation; timeout-state v3 made misses cheaper locally but live aborts still poisoned the next state read (`107s` before-state) and was killed during round-1 confirmation. Needs a classifier that avoids public `/api/state` after aborting a slow state request, or a much shorter per-round oracle.
