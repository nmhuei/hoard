# CPP-BBQ  ·  Pwn · 936 pts

## Challenge

**Remote:** `nc challs.nusgreyhats.org 31067` — **send the team token after connecting** (the instancer/gate expects it; the dist Dockerfile omits that token-check service, so the solve must send it itself on remote).

CPP = c plus plus

BBQ = battle blacksmith quit

Open the challenge with your team token: `tt_0_4M94ZAtZHgoJmRzJOu9Xkx2tvozkqJK24Q1y1m6t8` _(LIVE CREDENTIAL — restored for the active solve so the solver can capture the remote flag; **SCRUB before any git commit** per HARD RULE #3)_

Note: Max 1 concurrent connection per team

Change: Updated dist dockerfile for parity with remote service, solve should not be affected (previous dockerfile is renamed to old_Dockerfile for reference). This dockerfile does not include our team token checking service, so you have to additionally send that when solving on remote.

## Handout

```
updated_dist.zip
updated_dist/
├── chall            # the target binary
├── chall.cpp        # C++ source
├── Dockerfile       # updated dist — parity with remote (NO team-token-check service)
├── Dockerfile.build
├── old_Dockerfile   # previous dist Dockerfile, kept for reference
└── flag.txt
```

## Analysis

- **Name decode (organiser hint):** CPP = C++, BBQ = **B**attle / **B**lacksmith / **Q**uit — i.e. a menu-driven C++ game; the menu options are the interaction surface (classic heap/UAF/vtable-style C++ pwn).
- **Remote access:** one TCP connection (`nc challs.nusgreyhats.org 31067`), **max 1 concurrent connection per team**, then send the team token (held by operator, kept out of this file as a live credential). The provided `updated_dist` Dockerfile is for-parity but **does not** run the token-check front service, so the local build behaves like remote *minus* the token gate — the exploit must prepend the token send when run against remote.
- **Dist change:** organiser updated the dist Dockerfile for remote parity (old one → `old_Dockerfile`); per organiser the solve is unaffected.


- EXPLOIT COMPLETE (attempt-codex-02/solve.py), blocked on a fresh instance. C++ heap UAF: `battle` reward-count is a uint32 — queue 2^31+…+2^2 rewards to underflow it to 0xfffffffe, then a final 2^1 battle makes the reward destructor observe count==1 and free a still-referenced Potion chunk (UAF). Grow a 0x50 input through that freed chunk, then two stale `rename`s plant a fake Item + fake std::string whose vtable ptr → `win` (0x402476); `inspect` triggers it → prints `/flag.txt`. Self-consistent locally. **BLOCKER:** firing at remote now, the gate closes the connection immediately after the team token (token/instance expired — codex's earlier session got through to the menu). Needs a FRESH cpp-bbq instance/token (like greyhats-link).
- **[2026-06-30] Remote currently DOWN (organiser-side):** protocol confirmed — server prompts `Team token: `, we send the raw token, but it replies `Connection rejected: resolve API returned HTTP 502.` The token-resolve backend is erroring (HTTP 502). Exploit + token + format are correct; blocked purely on organiser infra. Retry when the resolve API is back up.
