# &lt;\w+ — Web

**Flag:** `SEKAI{l0g1c_l1v3s_1n_c0d3..._vuln_l1v3s_1n_t1m3!}`

## 1. Solve script

`writeup/submission/solve/solve_live.py` — the script that captured the flag.

## 2. TL;DR (≤100 words)

The Go note app sanitizes input with bluemonday + HTML unescape + regex tag-deletion, blocking any single write from storing a valid `<script>` tag. However, `PUT /notes/{id}` opens the file with `O_TRUNC` and writes without a file lock. Racing a long write (`Xscript>JS</script>`) against a short write (`<`) splices their outputs into `<script>JS</script>`. The prepared-connection last-byte-sync technique wins this race reliably. The resulting `console.log(document.cookie)` note is submitted to the Admin bot; the bot's console output returns the `FLAG` cookie.

## 3. Model + time

**gpt-5.5 (Codex)** built `solve_live.py` and verified the race locally against a Docker Compose stack. The operator ran the script live and submitted the winning note URL to the Admin bot. Total wall-clock: approximately 3–4 hours across two harness attempts (one earlier recon pass + the Codex build/test session).

## 4. Steering / prompts

- Operator identified the `O_TRUNC`-without-lock pattern in `main.go` and surfaced it as the key primitive in the README `## Analysis` section.
- Codex was directed to build a live racer with a `--strategy prepared` mode implementing last-byte synchronization to tighten the race window over TLS.
- Local Compose verification (`local_compose_cookie.log`) confirmed the splice before touching the live shared service.
- Operator submitted the winning note UUID to the hCaptcha-gated Admin bot form manually (CAPTCHA bypass is prohibited); bot console log returned the flag.
