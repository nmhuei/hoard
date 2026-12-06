# watch tv — legendyang

**Flag:** `NHNC{ssrf_tv_local_ec82392242c24b059c86fb9f4feca56b}`

## 1. Solve script

`writeup/submission/solve/live_description_ssrf.py` — creates a fresh instance, discovers the paired
noVNC "TV"/"panel" instance URLs, drives the noVNC canvas (Playwright) to search
`chal:8080/hitme` and click the poisoned result, then polls the panel for the flag.
`writeup/submission/solve/verify_live_panel_flag.py` — re-reads the panel body right after the trigger
to confirm the flag string round-tripped cleanly in that same run.

## 2. TL;DR (≤100 words)

The bundled Qt/PySide6 "TV" app renders a video's YouTube description in a `Text` element without
`textFormat: Text.PlainText`, so Qt Quick auto-detects HTML and renders `<img>` tags by fetching them.
Searching the in-app YouTube search for `chal:8080/hitme` surfaces a challenge-seeded video whose
description is `<img src="http://chal:8080/hitme">`. Opening that result makes the Qt process itself
(running inside the challenge network) fetch the internal-only host, and the paired "panel" instance
flips from `WAITING` to `SSRF DETECTED`, revealing the flag. Classic rich-text-render SSRF.

## 3. Model + time

GPT-5.5 (via Codex, `attempt-codex-05`) diagnosed the exact primitive (rich-text SSRF via video
description) and drove the live noVNC exploitation to capture the flag. Several earlier
Claude/Codex/GPT attempts (stego, argv-injection, Host-header tricks, config poisoning — see the
Archive Writeup / challenge README `## Dead ends`) ran first and ruled out the wrong hypotheses; total
elapsed wall-clock across all attempts on this challenge was roughly 4–4.5 hours, with the winning
attempt's live-exploitation phase (bundle fingerprinting → backend fuzzing → live noVNC drive →
verified flag) taking about 40 minutes.

## 4. Steering / prompts

Operator/orchestrator steering was decisive: after GPT's `attempt-gpt-01` proved the vulnerability
class (thumbnail/description SSRF, reproduced the Qt rich-text fetch locally) but couldn't find the
user-controllable injection path, the orchestrator relayed that exact diagnosis plus the open gap
("find how a user controls the thumbnail/description source on the remote instance") into
`attempt-codex-05`'s inbox. That steering redirected the session from a static
tool-fingerprinting pass onto fuzzing the live backend's `search`/`channel` inputs, which surfaced the
`chal:8080/hitme` → `watchtvpwn7391` seeded video that carried the payload description. An explicit
operator rule was also in force throughout: no OSINT (the vulnerability is in the code/service/binary,
not the internet).
