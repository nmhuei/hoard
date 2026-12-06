# &lt;\w+  ·  web · 439 pts

## Challenge

**Remote:** `https://ltw.chals.sekai.team`

HTML unescape + Regex to delete all = What can I do?

> [!NOTE]
> This challenge does not have access to internet, use `console.log` to exfil :)

> [!CONNECTION]
> https://ltw.chals.sekai.team

## Handout

- `web_&lt;_w+.tar.gz`

## Analysis

- The local handout contains only the Go note app and nginx proxy; `meta.yml` has `flag: ""` and there is no bot/flag source included, so the real flag is not recoverable from local files alone.
- The critical sanitizer path is `bluemonday.StrictPolicy().Sanitize` followed by exact `&lt;`/`&gt;` replacement and `regexp.MustCompile(`<(/)?\w+`).ReplaceAllString(..., "")`; the post-regex output appears unable to contain a newly-created HTML start tag of the form `<[A-Za-z]`.
- Regex self-overlap can synthesize end tags, e.g. `<<a/a` becomes `</a`, but local Chromium checks did not find an executable parser-quirk primitive from end tags or malformed `<!...`/`<?...` forms.
- New finding: the sanitizer-only no-start-tag result is bypassable across requests via the edit endpoint's file race. `PUT /notes/{id}` opens the note with `O_TRUNC` and then writes without locking, so racing a long safe output (`Xscript>JS</script>`) with a short safe output (`<`) can leave the stored file as `<script>JS</script>`.
- `solve/attempt-gpt-02/solve.py` implements the race helper; `python3 solve.py --self-test --js 'console.log(1337)'` reproduces the O_TRUNC splice locally without any remote access. The actual flag is still not recoverable from the offline files because no bot/flag material is included.
- **Process (live solve):** the target is a **shared persistent service** (`https://ltw.chals.sekai.team`) — there is NO per-team instance to launch. Note creation is via the app (no captcha); the **Admin bot submit form is hCaptcha-gated → the OPERATOR submits the note id manually** (HARD RULE: never bypass/solve a CAPTCHA). Build + LOCAL-test the full XSS via the handout `compose.yml` (runs app+proxy; use the live "Download config" for the bot config if needed). The bot has no internet so **exfil via `console.log`** — the bot's console output is returned to the submitter. Deliverable for the live step: the exact malicious-note payload + the created live note **UUID**; then STOP for the operator to submit it to the live Admin bot and return the console output.
- Codex attempt `solve/attempt-codex-01/solve_live.py` confirmed the race at the real HTTP-handler level against local compose: the padded `console.log(document.cookie)/*...*/` payload landed as a stable `<script>...</script>` note in `local_compose_cookie.log`.
- Live racing against `https://ltw.chals.sekai.team/notes/527799a3-06f7-4486-807e-cc6d48ac8d40` reached both stable endpoint states (`<` and `Xscript>...</script>`) but did not land the desired spliced `<script>...</script>` before Codex backed off to avoid pressuring the shared service; no candidate flag was recovered.

## Dead ends

- Straight escaped XSS payloads such as `&lt;script&gt;console.log(...)&lt;/script&gt;`, `&lt;img onerror=...&gt;`, and `&lt;svg/onload=...&gt;` are reduced to inert text/attributes with no opening tag.
- `uuid.Parse(id)` is used only as validation before reading `/app/notes/{id}`; generated note IDs are random UUIDs and the accepted UUID syntaxes do not provide a useful local path traversal primitive.
- Continuing to search for a one-request sanitizer bypass is probably the wrong direction: individual sanitized outputs still do not produce an HTML start tag; the useful primitive comes from cross-request file splicing in `PUT`, not from a single browser parser quirk.
- Codex checked the live app host for obvious bot paths (`/admin`, `/report`, `/submit`, `/bot`, `/admin-bot`); each routed back to the same note-app homepage, and the rCTF metadata exposed no separate bot/config URL.
