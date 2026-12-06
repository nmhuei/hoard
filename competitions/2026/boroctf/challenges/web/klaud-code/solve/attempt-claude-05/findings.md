---
model: claude-opus-4-8[1m]
approach: re-recon after 4 stuck attempts; CTFd API confirmed 57 solves + zero handout (so black-box, NOT source-dependent); found planted clue + dedup-bypass
outcome: SOLVED — flag boroCTF{kl@ud_c0d3d_btw_lol} via legacy promo KLAUD20OFF (from YouTube ad linked on /about.html) + case-insensitive-lookup/case-sensitive-dedup stacking to 100% off
---

## Notes
Target: https://9zkv6e70cc16.boroctf.com/ . Flag path (as priors mapped): POST /api/billing/upgrade returns flag only when session final_price===0; final_price=2000*(1-total_discount/100); total_discount mutated only by POST /api/billing/apply {code} with a valid code.

### Why priors (01-04) were stuck — wrong premise
They concluded "needs source handout (not shipped)". CTFd API `/api/v1/challenges/93` shows `files:[]` AND **57 solves** => fully black-box. The seed code is NOT brute-found; it's PLANTED.

### The two keys
1. **Seed code leak (OSINT-on-site):** /about.html lore: "We used to really suck at advertisement (ex. here)..." where *here* = `https://youtu.be/vDFLh16yJL8` ("Klaud Code" ad by CyberAcad). On-screen at the end: **"use code KLAUD20OFF on your next purchase!! :)"**. KLAUD20OFF = valid, 20% off (discount_applied:20).
2. **Stacking via dedup bypass:** apply uses a **case-insensitive lookup** but a **case-sensitive** per-session dedup (`active_codes` stores the raw string). Same code in 5 different cases each counts as new -> total_discount 20→40→60→80→100 -> final_price 0.
   Sequence: KLAUD20OFF, klaud20off, Klaud20off, kLAUD20OFF, KLAUD20Off (2.3s apart for the 2s rate-limit).

### Confirmed mechanics
- apply: 400 (not non-empty string / "Code already applied" exact-string dedup), 404 "Invalid promo code", 429 (2s/session validation cooldown; counts even 400s), 200 valid.
- exact same string re-applied -> 400 "Code already applied" (dedup IS present; prior README "no dedup" was wrong).
- Only the 20% code exists (KLAUD{1..100}OFF probe: only KLAUD20OFF). 100% needs 5 case-variants.
- Dev-mode stack traces ON (/app/... paths) but no source served; inherited-prototype keys as code all 404 (map is guarded).

solve.sh reproduces end-to-end from a fresh session.
