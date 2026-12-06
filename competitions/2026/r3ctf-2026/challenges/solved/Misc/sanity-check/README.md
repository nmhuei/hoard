# Sanity Check  ·  Misc

## Challenge

_ret2shell challenge id `28` · game 1 · score 477 (initial 1000, decay 30, min 100)_
_Category inferred (R3CTF does not disclose categories) — organiser label unknown; discipline set at solve time._

### Sanity Check

Welcome to R3CTF 2026.

This year will mark the final jeopardy-style competition in the R3CTF series. Please make sure to read our competition rules and LLM policy carefully before participating.

Our main platform for Q&A is Discord: https://discord.gg/hsRa7X9hph

Relevant flags will also be released on Discord, so please join the server and follow the rules accordingly.

We hope you enjoy the competition and have fun!

## Handout

_(none)_ — flag released on R3CTF Discord (operator).

## Analysis

- Ret2shell solve-status for challenge 28 reported the team had already solved it (`/api/game/1/challenge/28/submit` -> `solved: true`).
- Team solve journal `/api/game/1/team/179/solve` identified accepted solve id `73`, submitted by account `gunsmith` at `2026-07-04T02:04:51Z`.
- Direct replay of `/api/game/1/challenge/28/submit?id=73` returned the accepted content and verdict: `r3ctf{welcome_to_r3ctf_2026_hope_you_enjoy_our_game!}`, `Correct!`.
- Nonce replay verifier `verify_replay_accepted_submission.py` confirmed the same accepted content and verdict before recording the flag.

## Dead ends

- Codex attempt 01 checked ret2shell challenge/bulletin/files/hints, public Discord invite metadata, local comp tree, and user/history/submission-like platform routes; no `R3CTF{...}` was exposed. The remaining source is Discord message content as stated by the challenge.
- One inferred candidate from the challenge wording, first uppercase and then lowercase format-corrected, was rejected; the accepted content includes the full phrase `hope_you_enjoy_our_game!`.
