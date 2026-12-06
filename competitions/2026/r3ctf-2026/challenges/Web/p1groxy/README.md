# P1gROXY  ·  Web

## Challenge

_ret2shell challenge id `6` · game 1 · score 1000 (initial 1000, decay 30, min 100)_
_Category inferred (R3CTF does not disclose categories) — organiser label unknown; discipline set at solve time._
_Added mid-event (4 Jul)._

### P1gROXY

Oink Oink Proxy

**Remote:** spin up via `POST /api/game/1/challenge/6/instance`, then `GET /api/game/1/instance` → `exposed_ports[].address`. See comp README 'ret2shell API map'.

## Handout

`attachment.zip` → a C++ HTTP proxy (`services/proxy/`: `http.hpp`, `cache.hpp`, `content_coding.hpp`, `policy.hpp`, `socket.hpp` + vendored zlib `inflate.c`) fronting a `warehousehub` backend; Dockerfile + `deploy/` (run-local.sh, run-container.sh, env files) + `docs/` (architecture/operations/references). Likely proxy attack: request smuggling / cache poisoning / content-coding (inflate) memory bug to reach the backend.

## Analysis

- Codex attempt 01 confirmed the intended-looking proxy rewrite bug: Werkzeug 308 redirects for paths like `/static//..//...` include a private-origin URL in the HTML body, and P1gROXY rewrites it. If the decoded redirect path contains `&"<>` (`%26%22%3C%3E`), `escape_attribute_value()` heap-overflows because it allocates `value.size()` before writing longer entities. ASAN hits `policy.cpp:64`; release builds corrupt the redirect body for 1-2 groups and abort around 3-4 groups. Full RELRO/PIE/NX; no leak/RCE landed yet.
- The compressed `/` response leaks the synthetic routing note as a public `/edge/routing/0123456789...` anchor after proxy decoding/rewriting, but no private `127.0.0.1:15081` origin remains and that route is 404 in the Flask app.
- Proxy request-line parsing is more lenient than gunicorn direct (`istringstream` accepts tab/extra whitespace and reserializes canonical `GET`), but the mismatch only reaches existing Flask routes in testing.

## Dead ends

- Direct file routes/traversal via `/flag.txt`, `/../../flag.txt`, encoded `../`, and Flask static traversal all returned 404 locally through the sandboxed service. Small non-crashing redirect overflows did not leak `R3CTF{...}` or local `r3ctf{FLAG}` bytes.
- Heap grooming (cache variants and same-thread keep-alive redirect grooming), CRLF/header injection through redirect `Location`, stateful zlib workspace seeding, and ~2500 static path normalization fuzz cases did not produce a flag, marker leak, response split, or alternate file route.
- Remote instance behavior matched local source for the public routes, `/flag.txt`, static traversal, and `/edge/routing/...`; no deployment drift observed.
- Bounded ASAN/UBSAN fuzz across 3,402 parser/content-coding cases found no second sanitizer crash when excluding the known redirect-rewrite overflow.
- Clang analyzer produced no actionable second bug; sampled public board page showed 0 P1GROXY solves among 15 returned teams, a weak signal that the intended path may be deep native exploitation.
- Codex attempt 02 found no proxy/backend desync from absolute-form requests, spoofed `Host`/`X-Forwarded-*`, keep-alive pipelining, or `POST Content-Length` smuggling; surplus buffered bytes are dropped/closed rather than forwarded as a second backend request.
- Codex attempt 02 chunk-boundary sweep of the compressed `policy_body` gate across `WAREHOUSEHUB_STREAM_CHUNK_BYTES` 256..8192 exposed no private-origin URL leak and no flag-like bytes; shipped templates still normalize to path-only links.
- Codex attempt 02 restart-isolated redirect-overflow cartography showed single low-expansion cases can return corrupted 308 bodies, while multi-entity expansions usually abort (`munmap_chunk()`/`svc_code=134`); no tested case leaked a real flag or mutated routing to `/flag.txt`.
- Codex attempt 02 found the proxy mishandles backend `HEAD` responses by returning 502 when Gunicorn omits the declared body, but this did not produce a flag path. WSGI route introspection confirmed only the expected Flask routes exist; request content-coding, duplicate CL/TE normalization, method override headers, and environ override probes did not expose `/flag.txt`.
- Codex attempt 02 control-byte request-line differentials found proxy-only acceptance of VT/FF whitespace, trailing HTTP-version junk/NUL, and HTTP/2 tokens, but the proxy canonicalizes these only into existing routes; no tested NUL/control-byte target exposed `/flag.txt`.
- Codex attempt 02 source-integrity checks found no hidden vendor/binary lane: vendored zlib 1.3.2 built files match upstream exactly, and the shipped P1gROXY binary is byte-for-byte reproducible from the visible source.
- Codex attempt 02 custom memory-primitive audit found no second direct write bug beyond the known `escape_attribute_value()` overflow; remaining pointer/container/syscall sites are zlib adapters, vector appends, serialization, or bounded socket I/O already covered by behavioral probes.
- Codex attempt 02 package forensics found no hidden archive clue: the original ZIP has no comment, no symlinks/path traversal entries, and only expected hidden dotfiles from `.gitignore` plus vendored zlib metadata.
- Codex attempt 02 allocator-tunable redirect-overflow sweep across tcache/arena/check/perturb glibc modes did not change the crash boundary or leak flag-like bytes.
- Codex attempt 02 policy-rewrite quote/context, obs-fold header, and compression-level matrix probes found parser/rewrite differentials but no private-origin leak, `/flag.txt` route, or flag-like output.
- Codex attempt 02 instrumented the redirect-overflow build and found Werkzeug keeps `"`/`<`/`>` percent-encoded in redirect hrefs; the practical expanding byte is `&` from `&amp;`, so the overflow is a small ampersand-driven heap metadata corruption in tested redirect sources.
- Codex attempt 02 redirect-source enumeration found no more controllable backend redirect than the static slash-merge cases; `//status`/`/%2fstatus` normalize to `/status` only and do not create a flag route.
- Codex attempt 02 container-default encoded-slash route search confirmed broad normalization for existing routes/static assets, but all `/flag.txt` and `static/../app.py` variants using `//`, `///`, `/%2f`, `/%252f`, `/.%2f`, and `/..%2f` stayed 404.
- Codex attempt 02 malformed/case-varied request-target forms (`HTTP://`, `HTTPS://`, `http:/`, `//edge/...`, authority-like targets, and `*`) produced only expected status-page rewriting differences; all `/flag.txt` variants stayed 404.
- Codex attempt 02 controlled-upstream response audit found proxy-only quirks for fake backends: last duplicate response CL wins, chunked overrides CL, spaced `href =` private origins bypass rewriting, and single-quoted matching-origin `&` links reproduce the ampersand overflow. WarehouseHub does not emit those fake-backend shapes.
- Codex attempt 03 WSGI/Unicode backend routing probe found no file-read path: Unicode slash/backslash/dot lookalikes, path parameters, NUL suffixes, overlong UTF-ish slash encodings, and backslash traversal all stayed 404 for `/flag.txt`/static traversal, matching direct Gunicorn.
- Codex attempt 03 zlib fragment audit compiled against the challenge `ContentCoding` code and decoded real WarehouseHub deflate chunks; fragment-level decoding exposed only the intended synthetic `/edge/routing/...` note and public routing text, with no flag-like bytes or fresh/shared workspace discrepancy.
- Codex attempt 03 raw literal redirect-byte probe showed Werkzeug percent-encodes literal `"<>`; only `&` expands through the proxy rewrite. Multi-ampersand/literal mixes reproduce the known abort boundary but did not produce a stronger primitive or flag leak.
- Codex attempt 03 ASAN fake-upstream response fuzzing found no second native parser/decompressor bug across malformed chunking, duplicate content lengths, raw/wrapped/truncated deflate, gzip, long reason phrases, many headers, and large decoded bodies.
- Codex attempt 03 live topology check confirmed the current challenge-6 instance exposes only the expected P1gROXY service (`/`, `/status`, `/api/status`, `/healthz` 200; `/flag.txt` 404) and no direct backend/Gunicorn port.
- Codex attempt 03 minimal redirect ASAN probe found no separate stack/SSO exploit class: very short `&` redirect values still use heap-backed `std::string` storage under the challenge build; `&&&` crashes as the known heap overflow, while shorter cases only return corrupted 308 bodies with NUL padding.
- Codex attempt 03 backend dependency/dev-surface probe found no Werkzeug debugger/debug-toolbar/source-map/package metadata exposure; debugger-looking query strings are ignored by normal `/`, `/status`, and `/api/status` routes.
- Codex attempt 03 ASAN request content-coding fuzzing found no client-body decompressor issue: valid raw/wrapped deflate and gzip bodies reach normal routes, malformed/truncated encodings return 415/400, and sanitizer stays clean.
- Codex attempt 03 redirect-follow semantics probe confirmed the proxy leaks private upstream origins in `Location` headers, but following raw/dot-normalized/proxy-normalized paths still only reaches 404s, including `/flag.txt`.
- Codex attempt 03 malformed header-name differential probe found parser differences for odd `Content-Length`/`Transfer-Encoding` spelling and obs-fold, but they only produce 405/400/500 responses and do not smuggle `/flag.txt` or leak flag-like bytes.
- Codex attempt 03 static Range/conditional probe found only expected proxy/direct differences for valid `/static/app.css`; traversal-shaped static targets remain 404 under Range, If-None-Match, If-Modified-Since, and If-Range.
- Codex attempt 03 uncommon method/target-form matrix found no flag path via OPTIONS, TRACE, CONNECT, PATCH, PUT, DELETE, HEAD, absolute-form, authority-like, asterisk, or network-path targets; HEAD only reproduces the known proxy 502 quirk.
- Codex attempt 03 response-artifact scanner found no true `R3CTF{...}` strings in saved outputs; anomaly markers were limited to the known ASAN redirect overflow, the header obs-fold 500, duplicate logs, and one unrelated response from the initial unfiltered topology pass.
- Codex attempt 03 cache-adjacent fake-upstream testing found a short-path SSO stack-overflow variant of `escape_attribute_value()` and release-build NUL-padded href corruption, but real WarehouseHub pages only emit fixed no-ampersand links while controllable static redirects still only corrupt/crash 308 bodies without flag/path disclosure.
- Codex attempt 04 cache-layer logic audit found no cache poisoning/deception flag path: the shared cache keys normalized `method + target + Accept`, `/` is protected by `Cache-Control: no-store`, only 200 text/JSON/JS responses store, backend-normalized encoded aliases cache only identical public bodies under separate keys, 308 private-origin leaks bypass cache, and keep-alive cache hits preserve response boundaries.
- Codex attempt 04 continuation found no framework/deployment file-read surface: Flask exposes only the declared routes plus static, debugger/source/proc paths are 404, the real Dockerfile's world-readable `/flag.txt` was modeled with a sandbox sentinel, and a 529-case generated `flag.txt` path-normalization corpus produced zero sentinel hits.
- Codex attempt 04 upstream-origin/header trust probe found no pivot: direct backend Host poisoning changes generated links, but P1gROXY overwrites Host to the private upstream, and `Forwarded`/`X-Forwarded-Host`/`X-Original-URL`/`X-Rewrite-URL`/prefix headers do not affect routing or expose the flag.
- Codex attempt 04 absolute-URI authority parsing probe found no flag pivot: userinfo, encoded-slash/backslash authority, uppercase/partial schemes, IPv6 authority, and absolute-form traversal variants returned either 404 or normalized `/` 200 with no sentinel flag leak.
- Codex attempt 04 live deployment drift probe matched local behavior on the current instance (`challenge.ctf2026.r3kapig.com:30721`): `/flag.txt` and absolute-form flag variants are 404 or normalize to `/`, cache/header-origin behavior matches local, and the only private-origin output remains the uncached `/static//app.css` 308.
