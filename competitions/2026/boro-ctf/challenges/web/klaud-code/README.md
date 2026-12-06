# Klaud Code  ·  web · 300 pts

## Challenge

Klaud is the hot new AI company, offering their new MAX subscription for only $2,000/month!

You're stuck on the Free tier and broke, and your usage dies right after you say "hi".

Can you find a way to get Klaud Max for free?

Remote: `https://9zkv6e70cc16.boroctf.com/`

## Handout

None (no handout files — remote/description-only).

## Analysis

Express/Node app (dir `/app`, behind Cloudflare). Flag path is fully mapped: `POST /api/billing/upgrade` returns the flag (per `billing.js`) **only when the session's `final_price === 0`**; `final_price = base_price(2000) - total_discount`; the **only** mutator of `total_discount` is `POST /api/billing/apply {code}` with a **valid promo code**. Challenge text "leveraged our promo architecture to its logical conclusion" + billing.js hints ("Applied codes display removed", "Progress tracking handled server-side") => intended bug = **stack a valid promo code** (no dedup; the per-session 2s "Excessive validation attempts" rate-limit appears to gate only invalid-code validation) until discount >= 2000.

Decorative/red-herring surface (all confirmed no-ops): `session_jwt` cookie (fake sig `..._v4l1d4t10n_f4k3`; forging tier/admin/alg:none ignored — billing uses `connect.sid` session only); `/api/chat` (5 canned keyword responses, not a real LLM, no injection/leak); `klaud-mythos` model "Level 5 Clearance" restriction; workspace create (`tier`/`owner`/`__proto__` ignored — no mass-assign/proto-pollution); IDOR on `/api/workspaces/:id/config`.

## Dead ends

- Promo-code guessing: ~700 themed/lore/Anthropic-parody/lowercase/version/legacy codes + full 2-char & 3-char uppercase + 4-digit numeric + KLD###/KL## keyspaces (~18k reqs) — all 404 "Invalid promo code". Fresh sessions are NOT rate-limited (0×429), so brute is *possible* but the code is not short/themed and likely a random/long string. No valid seed code obtainable black-box.
- No source/code leak anywhere: HTML/JS/Set-Cookie/headers/source-maps/robots/error-stack/chat/workspace-config/internal_routing_id all checked.
- JWT forgery, mass-assignment (apply/upgrade/create), prototype pollution, HPP, content-type tricks, legacy `Klaud-Auth-Token`/`X-API-Version:v1` headers, self-validating-token-as-code (JWT / kl_live) — all no-ops. Blocked on the seed promo code; needs the app source.
