# If n00bcak could dream — Web

**Flag:** `grey{The fault, dear n00bcak, is not in our stars, but in our compatibility...}`

## 1. Solve script

`writeup/submission/solve/solve.py` (curated — the minimal set that reproduces the flag).

## 2. TL;DR (≤100 words)

The Django gateway validates credentials using `request.POST.get("user")` (returns the
**last** duplicate key), but then re-parses the raw body into a Werkzeug `MultiDict`
and passes it to `requests.get()` as query params (which encodes the **first** duplicate
key). Sending `user=n00bcak&user=<throwaway>&password=<pw>` authenticates as the
throwaway (Django sees `<throwaway>` last) while the upstream Flask call fetches
`n00bcak`'s dream (Werkzeug sees `n00bcak` first), leaking the flag.

## 3. Model + time

Codex (GPT-5.5) via the `attempt-codex-01` session. Single autonomous attempt;
wall-clock estimated under 10 minutes (one attempt folder, no dead ends recorded).

## 4. Steering / prompts

None — fully autonomous. The Codex solver identified the parser differential from
source reading alone, confirmed the last-vs-first split in the sandbox, and produced
the exploit script without human steering. Nonce gate re-run (`VERIFY_NONCE=VERIFY-codex01-ifn00bcak-20260629-01`) confirmed the flag before reporting.
