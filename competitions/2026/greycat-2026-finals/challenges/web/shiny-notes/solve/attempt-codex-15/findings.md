---
model: gpt-5.5
approach: Stored/DOM/reflected XSS in bot-rendered application pages other than encrypted note_view; source sink inventory plus local Chromium bot/DOM probes, with no transport-layer desync.
outcome: stuck - lane exhausted locally; no attacker-controllable executable sink outside note_view
phase: app-xss-resteer
---

## Notes

- Copied the tapped local-stack harness from `attempt-codex-13/` into this folder and repointed it to `shiny-notes-local-tapped-15`, port `33185`, and local known flag `grey{LOCAL_app_xss_attempt15}`. Scripts copied/repointed: `local_stack_tapped.sh`, `backend_tap.py`, `pull_backend_tap_log.sh`, `reset_tap.sh`, `stage1_seed.py`, `exploit_stage1_reference.py`, `supervisord_tapped.conf`, `varnish_tapped.vcl`.
- Static source inventory is saved as `source_sink_inventory.py` / `source_sink_inventory.json`.
  - Routes render only `register.html`, `login.html`, and `note.html`; `/note` POST redirects back to `/note`.
  - Template sinks:
    - `base.html:32` renders flash messages, but all flashes in `app.py` are fixed constants.
    - `note.html:5` renders `username` in an HTML text node with normal Jinja autoescaping.
    - `note.html:15` renders `note_edit` inside `<textarea>` with normal Jinja autoescaping.
    - `note.html:22` is the known executing sink: `note_view | tojson` assigned to `innerHTML`.
  - Client JS has no `location`, `hash`, `search`, `postMessage`, `JSON.parse`, `eval`, or `document.write` sink. The only detected client DOM write is `note_view.innerHTML`.
- DB/schema inventory is saved as `db_surface_probe.py` / `db_surface_probe.json`.
  - The deployed schema has only one table: `users(username, nonce, ciphertext)`.
  - There is no note title, metadata column, public/recent notes table, username list, or cross-user feed that could render an attacker row to the bot.
- Live Chromium DOM probe is saved as `dom_capture_playwright.py`, `run_dom_capture.sh`, `dom_capture.out`, and `dom_capture.json`.
  - Normal bot route renders `/register -> /note -> /note` as expected.
  - A registered username payload `<img src=x onerror="fetch('/__xss_username__')">` appears in `<h1>` only as escaped text: `&lt;img ... &gt;`; marker requests stayed empty.
  - A textarea breakout payload `</textarea><img ...>` appears escaped in both `#note-view` and `<textarea>` when saved via the normal `/note` path; marker requests stayed empty.
- SQLi-session username DOM probe is saved as `sqli_session_username_dom_probe.py`, `run_sqli_session_username_dom_probe.sh`, `sqli_session_username_dom_probe.out`, and `sqli_session_username_dom_probe.json`.
  - Used the proven Big5 UNION login shape and appended `<img src=x onerror="fetch('/__xss_sqli_session_username__')">` to the raw session username bytes after the SQL comment.
  - `/note` rendered the raw SQLi username bytes in `<h1>`, but the payload was escaped as `&lt;img ... &gt;`; `marker_requests` was empty.
  - The UNION-selected note body rendered only through the known `note_view` path, confirming this did not discover a second sink.
- Cross-user bot-cadence probe is saved as `cross_user_bot_watch.py`, `run_cross_user_bot_watch.sh`, `cross_user_bot_watch_seed.out`, `cross_user_bot_watch_summary.out`, and before/after logs.
  - Restarted the local stack cleanly first; `bot_clean_start_logs.out` shows the bundled bot completed a normal known-flag cycle.
  - Planted an attacker row with username marker `__xss_cross_user_attempt15__` and note marker `__xss_cross_user_attempt15___note`, then waited across multiple bot cycles.
  - `cross_user_bot_watch_summary.out` shows no marker in container logs while the bot completed normal cycles. The attacker row is private; the bot does not render it via any hidden list/feed.
- Reflected/URL probe is saved as `reflection_dom_url_probe.py` / `reflection_dom_url_probe.json`.
  - Probed `/`, `/login`, `/register`, `/note`, `/logout`, and a 404 with `next`, `redirect`, `error`, and `q` parameters.
  - No marker appeared in response headers or bodies; no open redirect/reflected error body sink was found.

Conclusion: this re-steer was worth checking, but it is locally exhausted. For this handout, the only attacker-controllable executable application sink remains `note_view.innerHTML`, and getting attacker-controlled bytes into the bot's origin still requires either decrypting/mutating the bot's own encrypted row under the bot key or confusing the bot into rendering another session's `note_view`. No local known-flag exfiltration was achieved on the stored/DOM/reflected XSS lane, and I did not touch the live instance.
