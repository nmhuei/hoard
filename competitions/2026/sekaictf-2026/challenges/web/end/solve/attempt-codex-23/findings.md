---
model: gpt-5.5
approach: Angle 5 adversarial source re-audit for non-browser logic/protocol bugs
outcome: stuck - no missed source-level key/flag leak found
phase: blocked
---

## Notes

- Read the current `README.md` and the handout source cold: `proxy/app.js`, `api/app.py`, `bot/bot.js`, `bot/app.js`, `proxy/static/{admin.html,index.html,preview.js}`. The source reduction still holds: the flag is `OAUTH_SECRET`; the API only returns it through `/messages/search` after exact `hmac.compare_digest(key, API_KEY)`; the 16-hex `API_KEY` appears only in cookie-gated `/admin`.
- Used the faithful bundled-Chromium-126 lab template in an isolated copy at `solve/attempt-codex-23/lab`. The copied template had hardcoded host ports, so I patched only the copy's `docker-compose.yml` to honor `.env` and ran project `endlab23` on host `3023/8023`. The lab was torn down with `docker compose -p endlab23 down`; no `endlab23` containers remain.
- `/view` request-target escape audit: Node's WHATWG URL normalization removes literal and encoded `..` before the `/view/<name>/...` regex; absolute-looking payloads stay path data under the stored upstream. Lab results:
  - `/view/evil/%2f%2fapi:9090/messages/search` reached evil as `/%2f%2fapi:9090/messages/search`, not API.
  - `/view/evil//api:9090/messages/search` reached evil as `/api:9090/messages/search`.
  - `/view/evil/%5c%5capi:9090/messages/search`, `/view/evil/http://api:9090/messages/search`, and CRLF-looking `%0d%0a` stayed path data.
  - Query strings/fragments did not affect `target.hostname`; fragment is client-side only.
- Forwarded-header audit: the proxy deletes `Host`, `Cookie`, and `Referer` before the upstream request. In lab, evil saw `host: evil:8080`, empty `cookie`, empty `referer`, and preserved only non-secret headers like `X-Probe`. No admin token, API key, or useful browser secret appears upstream.
- Attacker-controlled `/view` response headers are real but not enough for Stage 1. Lab confirmed `Location`, `Refresh`, `Link`, arbitrary `Content-Type`, status, and `Set-Cookie` survive the proxy. They can navigate/preload/set path cookies on origin P, but they only give status/navigation/length-style observables. `/admin` is fixed-length/value-independent and does not put the key into a request header or URL, so this cannot recover the 16-hex value.
- Cookie overwrite/shadow audit: upstream can set `session=evil; Path=/admin`, but `checkAuth()` scans all cookie parts and returns true if any `session` equals the real token. Lab check:
  - `Cookie: session=evil` -> 403.
  - `Cookie: session=evil; session=<real-token>` -> 200 and admin key rendered.
  - `Cookie: session=<real-token>; session=evil` -> 200 and admin key rendered.
  Shadowing cannot forge the unknown token and does not suppress a valid token.
- API source audit: raw `Host` split is permissive, but only for clients that can send impossible browser Host headers. From the bot/backnet container:
  - `Host: api:9090` -> API guard passes, then 401 for wrong key.
  - `Host: evil.com` -> 403.
  - `Host: api:anything`, `localhost:anything`, `127.0.0.1:anything` -> guard passes, then 401.
  A browser URL cannot synthesize those invalid Host values; `/add`/`proxyTo` cannot synthesize them either because forwarded `Host` is `target.host` from a valid WHATWG URL.
- Bot direct-API audit: submitting `http://api:9090/messages/search?key=x&q=` to the bot makes Chromium request the API directly; the API returns 401 and a favicon 404. The bot does not return page contents to the attacker, and the browser cannot make a key-bearing request because the key is not in the bot environment.
- `/add` reflection audit: `desc` is sliced to 200 and HTML-escaped on `/`; `/admin` ignores `desc` entirely and lists only `[a-z0-9]{4,32}` page names. Lab added a page with `<img src=x onerror=alert(1)>`; `/` rendered escaped text, `/admin` rendered only the safe name link.
- XS-leak catalog mapping for this source-audit angle: connection-pool/frame-count/cache/CSP/media/performance/status oracles all need a value-dependent state change. This app's `/admin` has fixed status, fixed length, no key-dependent subresources/frames/cache keys, and no attacker-controlled markup near the key. The source-level response-header/cookie capability does not change that.
- Net: Angle 5 found no missed non-browser logic/protocol bug. The remaining blocker is still a full-content read of malformed HTML5 `/admin` in the cookie-carrying, no-JS proxy-origin context.
