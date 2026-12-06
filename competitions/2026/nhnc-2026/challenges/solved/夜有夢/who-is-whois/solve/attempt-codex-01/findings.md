---
model: gpt-5.5
approach: WHOIS argument injection to Redis, Redis-backed Jinja template write, request-arg SSTI jail bypass
outcome: flag
phase: done
confidence: high
---

## Notes

Session launched against `attempt-codex-01`.
- 2026-07-04: No `solve/INBOX.md` present at start. Challenge has no handout; real surface is `http://chal2.teagod.tech:8003/`.
- Created instancer target with the local CTFd token (token not stored). First instance expired; final working instance was `http://e8fe605d01e94475a3eb418ecd20d9420.chal2.teagod.tech:8003`.
- `/render?tpl=about` disclosed the objective: execute root `/flag`. `/api/whois` shells out to `whois` with an input jail; spaces are allowed, so `-h 127.0.0.1 -p 6379 PING` reaches local Redis through the WHOIS client.
- Redis accepted `CONFIG SET dir /app/tpl`, `CONFIG SET dbfilename <name>.tpl`, `SET`, and `SAVE`, giving a write primitive for templates rendered by `/render?tpl=<name>`.
- Direct Jinja SSTI payloads are blocked by a second template jail on literal `_`, `globals`, `popen`, `read`, and `flag`. Bypass: write a template containing only safe syntax and pull forbidden attribute names from `request.args`, e.g. `request|attr(request.args.a)`.
- Final exploit script: `solve_request_attr.py`. It writes `rceattr.tpl` via Redis, then renders it with query args for `__class__`, `__init__`, `__globals__`, `__getitem__`, `__builtins__`, `__import__`, `popen`, `/flag`, and `read`.
- Nonce-bound reproduction succeeded with server-rendered nonce `codexverify-1783127375-whois` in the same response as `NHNC{wH0is_t0_R3d1s_s5Rf_Tq9x_Z7mP_97a927514e434dca8c2511df79e92bba}`.
- Caveat: no callable `verify_flag` MCP tool was exposed in this Codex session; the exploit was rerun end-to-end with a fresh server-echoed nonce as the reproducibility check.
