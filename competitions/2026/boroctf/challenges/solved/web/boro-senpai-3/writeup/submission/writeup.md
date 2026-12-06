# boro-senpai 3 — web — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{th@nk_y0u_y0u_d!d_w3ll_!_l0v3_y0U<3}`

## 1. Solve script

`solve/solve.sh` — single `curl` call with `?include_deleted=true` appended to the deleted user's API endpoint; inline Python extracts the flag from `mod_notes`.

## 2. TL;DR — vuln + how to solve (≤100 words)

The AobaNet platform soft-deletes accounts (sets `deleted_at`, filters from normal queries) but the `/api/user/<username>` endpoint accepts `?include_deleted=true` with no authorization check. Passing that parameter returns Mai Sakurajima's full record including the moderator-only `mod_notes` field, which contains the flag. No auth required — one unauthenticated GET request is sufficient.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~10 min (single attempt).

## 4. Steering / particular prompts

Triaged the platform as a social-media REST API; the challenge flavour ("the internet doesn't actually delete things") pointed directly to soft-delete bypass. Tested `?include_deleted=true` as the first parameter variant — it worked immediately. The `mod_notes` field in the JSON response was the only field containing the flag pattern.
