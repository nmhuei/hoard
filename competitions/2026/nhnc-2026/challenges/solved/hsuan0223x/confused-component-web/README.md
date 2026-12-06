# Confused Component - Web  ·  hsuan0223x · 500 pts

## Challenge

**Remote:** `http://chal3.teagod.tech:9000/`

Component Vault moved its authentication logic into a portable component.

The previewer treats a path as data.
The loader treats it as something else.

Start an instance from the instancer, then find the flag.

## Handout

_(none)_

## Analysis

- Codex attempt 01 confirmed the intended confusion: after spawning an instance, direct `GET /assets/manual.css;name=auth;handler=component` returns a 560-byte `application/wasm` auth component instead of CSS.
- The successful path is to read the component-loader response headers: the same auth-component request returns `X-Web-Flag`.
- `solve/attempt-codex-01/solve.py` reproduces the flag by requesting `/assets/manual.css;name=auth;handler=component?nonce=<nonce>` and extracting `X-Web-Flag`.

## Dead ends

- Direct component loader names other than `auth` (`flag`, `admin`, `login`, traversal variants) returned `handler not found`.
- `/login` remained `401 login temporarily unavailable` for tested non-empty `payload`/`proof` queries; preview handler only echoes normalized path metadata and did not execute `verify`.
- Static path traversal and common Python source routes did not expose `/flag` or server source.
- The leaked auth component contains a `CCVM1@` blob with per-instance digest data and fixed bytecode, but reversing it was unnecessary; the flag is exposed in the loader response header.
