---
model: gpt-5.5
approach: Transform-domain pkg/V8 cached-data recovery of whcms-web/whcms-signer, with controlled sourceless-bytecode route execution instead of service instrumentation or UOV algebra.
outcome: no-flag
phase: transform-domain
---

## Notes

- Re-read `solve/INBOX.md` first. It explicitly bans OSINT and UOV re-grind; I treated "transform-domain" as recovering the transformed pkg/V8 code domain for the remaining initial-admin-access gap.
- All new work stayed in `solve/attempt-codex-01/`.

### Scripts and outputs

- `pkg_transform_map.py` / `pkg_transform_map.out` / `pkgmap/`: mapped pkg markers, high-entropy tail windows, and app-looking string carves.
- `pkg_placeholder_decode.py` / `pkg_placeholders.out`: confirmed `pkg` bootstrap/prelude layout.
- `carve_pkg_prelude.py` / `prelude/`: carved readable pkg prelude JS from all three large binaries.
- `extract_pkg_vfs.js` / `extract_pkg_vfs_web.out` / `pkg_vfs_web/`: used embedded Node (`PKG_EXECPATH=PKG_INVOKE_NODEJS`) to Brotli-decompress the pkg VFS. Python extractor `extract_pkg_vfs.py` was kept but Python Brotli was unavailable in the sandbox.
- `cache_blob_strings.py` / `blob_strings_focus.txt`: mined literals from sourceless V8 cached-data blobs.
- `compile_cached_blob.js` / `bytecode_config.out`: sanity-checked cached-data acceptance with V8 bytecode printing.
- `route_recover_from_blobs.js` / `route_recover_web.clean.json` / `route_fuzz_summary.json`: executed recovered sourceless CommonJS modules inside controlled Express/multer/sqlite/fs/http/fetch stubs to recover routes and handler behavior without running the real service.
- `bytecode_server_route_recover.out` and `bytecode_unfiltered_route_recover.out`: V8 bytecode-print attempts; useful mostly for loader/runtime constants, not enough to reconstruct anonymous app handlers directly.

### Concrete findings

- `whcms-web` is a `pkg` 6.20.0 binary. Recovered VFS metadata:
  - entrypoint `/snapshot/chal/src/server.js`
  - Brotli compression (`DOCOMPRESS=2`)
  - payload start `70787864`, size `3828574`
  - 1188 VFS entries.
- App source files under `/snapshot/chal/src/*.js` are sourceless V8 cached-data blobs (`STORE_BLOB` only), including `server.js`, `auth.js`, `config.js`, `db.js`, `signer.js`, `token.js`, and `crypto/uov.js`.
- Recovered route table:
  - signer: `POST /sign-token`
  - web: `GET /`, `GET /post/:id`, `GET /login`, `GET /logout`, `GET /dashboard`, `POST /upload`, `POST /dashboard/posts`, `GET /public-key`
  - web also registers an HTTP `upgrade` handler named `proxyWsUpgrade`.
- Dashboard behavior: authenticated `GET /dashboard` reads `/run/whcms/signer_secret` and POSTs to `http://127.0.0.1:9100/sign-token` with:
  - `content-type: application/json`
  - `x-whcms-internal: <signer_secret>`
  - body `{"username":"<current user>","role":"<current role>"}`
  This mints only the current session user's realtime token; no client-controlled signer URL/header appeared.
- Login behavior: `GET /login?username=...&password=...` uses parameterized SQL:
  - `SELECT id, username, role, password_hash FROM users WHERE username = ?`
  It sets a `sid` cookie on successful password match. The observed sid is 48 hex chars; bytecode execution touches `crypto.randomBytes`, so I did not find a predictable-session path.
- Upload behavior: `POST /upload` is protected by `requireLogin` and writes:
  - `/app/uploads/<currentUser.username>/<req.body.username>/<timestamp>-<rand>.png`
  `../whale` is rejected by the realpath check. Slashes create nested directories; semicolon `.png` names are accepted, but still post-auth.
- Post behavior: `POST /dashboard/posts` is protected by `requireLogin`. Handler fuzzing found a raw interpolated SQL insert for accepted simple content:
  - `INSERT INTO posts (title, body, public, author, created_at) VALUES ('A', 'A', 1, 'whale', '...')`
  Inputs with spaces/HTML were rejected by a content gate; simple alnum/URL/NHNC-shaped values inserted. This is a real post-auth SQL injection surface, but I did not find a way to reach it pre-auth or turn it into initial admin/session access.
- Minimal live GETs only confirmed `https://nhnc-whale.whale-tw.com/` is the instancer UI, not the challenge container. I did not start/probe an instance API.

### Outcome

No verified flag. The transform-domain pass recovered the app structure and found post-auth raw SQL insertion, but no unauthenticated signer reachability, trusted-header bypass, login bypass, predictable session, or admin HTTP session bridge.

### Resume experiment: direct auth/session module API

- New angle: direct black-box execution of recovered `auth.js` as a module API, instead of route-table recovery or UOV/signature work.
- Script/output: `auth_session_probe.js` -> `auth_session_probe.json`, run through `sandbox/box` with the pkg-embedded Node.
- Findings:
  - `auth.js` exports `sha256Hex`, `findUser`, `issueSession`, `clearSession`, `currentUser`, and `requireLogin`.
  - `issueSession(user)` calls `crypto.randomBytes(24)` and returns a 48-hex sid. It does not set the cookie itself.
  - `currentUser` maps a valid sid back to a copied `{id, username, role}` session object. Mutating the original user object after `issueSession` does not change the stored session.
  - Unknown/empty/array sids produce `req.user = null`; `requireLogin` only checks whether `req.user` exists and redirects unauthenticated requests to `/login`.
  - A synthetic object sid with a custom `toString()` can coerce to a valid sid inside this harness, but normal cookie parsing yields strings; I do not see a client path to make `req.cookies.sid` an object pre-auth.
- Result: no initial-admin/session-fixation bridge found in the auth module.
