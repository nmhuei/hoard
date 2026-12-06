# Authorization / Token Flow

Recovered from already-materialized pkg cached modules and prior direct `whws` analysis.

## HTTP Session Layer

- `GET /login` checks a sqlite row selected by exact username and compares SHA-256(password) to `password_hash`.
- `issueSession(user)` creates a 48-hex `sid` from random bytes and stores the copied user in an in-memory map.
- `currentUser` only maps an exact `sid` cookie to that in-memory user; there is no DB-backed or signed-cookie session verifier.
- `/dashboard`, `/upload`, and `/dashboard/posts` all pass through `requireLogin`.

## Routes

- route table unavailable in this run; see prior harness report

## Realtime Token Issuance

- Authenticated `/dashboard` asks the local signer for the server-side session user only.
- The signer endpoint is `POST /sign-token` on loopback with header `x-whcms-internal: <signer_secret>`.
- Body shape is `{"username":"...","role":"..."}`; client query/body/header values on `/dashboard` do not choose this body.
- `signer_secret` provenance is CSPRNG: `whcms-init` writes `crypto.randomBytes(32).toString('hex')` to `/run/whcms/signer_secret`.

## Token Wire Format

- `canonicalPayload(username, role, exp)` is `v1|username=<username>|role=<role>|exp=<exp>`.
- Token wire is `base64url(payload).<80 hex signature>`.
- `verifyToken(publicKeyPath, token)` decodes the payload, parses the exact field order, rejects duplicate/injected fields, checks expiry, parses the 40-byte signature, and verifies the UOV signature over the payload bytes.

## Native whws Authorization

- Websocket message types found: `auth`, `message`, `process`.
- `auth` requires a realtime token; `process` requires authenticated user `username == "whale"`.
- `process` scans existing files under `/app/uploads/<username>` and runs unquoted ffmpeg on `.jpg`/`.png` entries, but it does not write uploaded media bytes itself.

## Prior Evidence Snippets

- signer secret trace: secret_equals_random_return=None, random_arg_counts={'1': 13487, '16': 3, '32': 1}
- whws process requires auth: True; whale gate: True; write path in process region: False
- issued good token: `"djF8dXNlcm5hbWU9d2hhbGV8cm9sZT1hZG1pbnxleHA9MTc4MzIyMDQ3OA.16f16edd89f245be5713a79fdc43355010184a19dde6228ca3e7b49c54d7e137593cf13d1f805a92"`
- verifyToken(pubPath, good): `{"exp": "1783220478", "keys": ["username", "role", "exp"], "role": "admin", "type": "Object", "username": "whale"}`
- parsePayload(good payload): `{"exp": "1783220478", "keys": ["username", "role", "exp"], "role": "admin", "type": "Object", "username": "whale"}`
- verifyToken(pubPath, inj): `null`
- parsePayload(inj payload): `null`
