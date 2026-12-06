# boro-senpai 2 — web — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{w1sh_w3_c0uld_g0_2_th3_m00n_t0g3th3r}`

## 1. Solve script

`solve/solve.sh` — single `curl` POST to `/api/pulse` with `"url":"http://internal-api/flag"`,
piped into a Python one-liner that unwraps the double-JSON response and prints the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

The `/api/pulse` endpoint is an SSRF proxy: it fetches a caller-supplied URL server-side. A
blocklist blocks `127.0.0.1`/`localhost` but not the internal Docker service name `internal-api`.
Sending `{"url":"http://internal-api/flag"}` bypasses the blocklist, reaches the internal flag
endpoint, and returns its JSON response inside the `body` field. Parsing the nested JSON yields the
flag directly. One request, no auth required.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~10 min (single attempt).

## 4. Steering / particular prompts

Identified SSRF from the "NetPulse uptime checker" framing. Tried loopback addresses first (blocked),
then pivoted to the Docker service-name bypass (`internal-api`) — the most common escape from a
naive loopback blocklist in containerised CTF challenges.
