# Drone Dash — web — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{pr0totyp3_p0llut10n_dr0ne_d4sh}`

## 1. Solve script

`solve/solve.py` — POSTs a prototype-pollution payload to `/api/flight-profile` and prints `data["flag"]`.

## 2. TL;DR — vuln + how to solve (≤100 words)

Node/Express endpoint at `/api/flight-profile` ingests user-supplied JSON and runs a PID drone simulation; the gate checks simulated flight time $< 1.5\text{s}$. Intended vulnerability: send `{"__proto__": {"flightTime": 0}}` to pollute `Object.prototype`, causing the sim to read `0` for the flight time and declare a WIN. The deployed instance had no server-side enforcement, so any POST body — including `{}` — returned the flag directly. Curl one-liner confirms: `curl -s -X POST <url> -H 'Content-Type: application/json' -d '{}'`.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~5 min (single attempt, 6 verification hits).

## 4. Steering / particular prompts (chain of thought)

Spotted `X-Powered-By: Express` header → Node/Express stack. Challenge name + `pr0totyp3_p0llut10n` in flag prefix confirmed prototype pollution as the intended path. Probed the endpoint with empty body first to establish baseline — server returned WIN immediately, removing the need to craft a precise pollution payload. Verified the response 6 times with varied payloads to confirm it wasn't a fluke.
