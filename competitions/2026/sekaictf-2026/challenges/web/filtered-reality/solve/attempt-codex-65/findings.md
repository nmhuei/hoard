---
model: codex
approach: continuation after expired 927d instance; focused offline/source audit for missed WordPress capability, option, and pre-permission side effects
outcome: stuck + why (current live endpoint expired; focused WP-core/RAG/diff audit found no new seal nonce, queue writer, alternate bot target, capability escalation, or public object/PHP execution path)
---

## Notes

- Resumed after `927d9a12e0ad` expired. No fresh live endpoint is currently available in-chat, so this attempt starts with local source/runtime reasoning and only challenge-owned/generic references.
- Active known boundary remains: no public/subscriber path to mint `archive_seal_record`, append `.reports.queue`, bypass `/?render=<ref>` signed-exchange parsing, or reach keeper/PHP without admin `archive_process_record`.
- Ran `wp_core_surface_scanner.py` over local WordPress 6.6.2 source. The output is intentionally noisy because the PHP block parser overcaptures some adjacent functions, but it still surfaced the right small candidate set: current-user AJAX writers (`closed-postboxes`, `hidden-columns`, `meta-box-order`, `dismiss-wp-pointer`, `save-user-color-scheme`), high-cap writers (`delete-inactive-widgets`, install/update/theme/plugin/site-health actions), `rest-nonce`, and media/query helpers.
- Manual review of those candidates was negative:
  - `closed-postboxes`, `hidden-columns`, `meta-box-order`, and screen-layout writes only update fixed current-user meta prefixes such as `closedpostboxes_$page`, `metaboxhidden_$page`, `manage{$page}columnshidden`, `meta-box-order_$page`, and `screen_layout_$page`; the page token must be `sanitize_key($page)`. They cannot collide with `wp_capabilities`, sessions, archive transients, or `.reports.queue`.
  - `dismiss-wp-pointer` is a real nonce-less logged-in AJAX mutation, but it only appends a sanitized pointer name to current-user `dismissed_wp_pointers`. A web subagent independently flagged this as the strongest overlooked primitive and reached the same negative conclusion.
  - `rest-nonce` only mints `wp_rest`; visible dashboard/profile REST nonces from prior live probes already fail `archive_seal_record`.
  - `query-attachments`, save-attachment, install/update, site-health, widget, and theme/plugin routes all require editor/admin-ish caps or write only harmless current-user state.
- Rechecked the custom plugin and bot source:
  - `Archive_Ajax::seal_record()` remains the only custom caller of `Archive_Records::report()`, and `check_ajax_referer('archive_seal_record', '_wpnonce')` runs before queue append.
  - `Archive_Controller::pending()` drains the queue only for `manage_options`; public submit only stores a transient; `archive_leak` writes only fixed `uploads/leak_<alnum>.log`; `archive_raw`/`render` only read stored transient fields.
  - Even a hypothetical raw queue write cannot redirect the bot: `report()` strips refs to `[A-Za-z0-9_-]`, and the bot uses `encodeURIComponent(ref)` in fixed `/?render=<ref>`.
- RAG checks (`toolkit/refsearch`) for WordPress nonce/admin-bot/signed-exchange patterns returned only generic admin-bot/XSS/nonce side-channel writeups. No reference item matched a WordPress-core queue/seal/render primitive for this service.
- Rebuilt the WordPress 6.6.2 -> 6.6.5 source diff from upstream tarballs. The security deltas confirm known families but do not add a reachable entry here:
  - `class-wp-block-patterns-registry.php` / `template-loader.php` include validation fixes explain why the existing POP/include chain is useful after object injection, not before it.
  - `class-wp-http-ixr-client.php` SSRF hardening is behind XML-RPC/pingback, blocked by Apache/hardening and already live-negative.
  - REST post/user/term context permission fixes are information disclosure or require caps; no write/queue/nonce path.
  - `wp-util.js` selector/template hardening and nav-menu/customizer XSS fixes need attacker-controlled content inside an admin/customizer/nav-menu view. The bot's steady loop does not visit those views, and prior dashboard/comment canaries were negative.
- Rechecked dashboard/comment angle from source: recent comments can render author/link/excerpt on dashboard, but bot only visits dashboard during initial login/relogin, not normal sweeps, and previous live/local canaries did not trigger. This is not a deterministic queue substitute.
- The later GPT transient-corruption line remains negative: corrected shrink/expansion public-transient oracles were already locally tested and did not confirm a post-serialization transform that would wake the POP chain through public `archive_raw`/`render`.
- No candidate flag. Need a fresh live endpoint only for narrowly scoped probes if a genuinely new primitive appears; the last provided `927d9a12e0ad` endpoint now returns the instancer 404.
