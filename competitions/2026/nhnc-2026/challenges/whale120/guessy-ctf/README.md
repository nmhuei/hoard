# Guessy CTF  ·  whale120 · 500 pts

## Challenge

I had a new friend in NHNC Discord Server who is kinda a special guy and special player XD  
Find him/her and his/her blog and start **"GUESSING"**    
`P.S. This Guessy CTF is just a silly tradition in NHNC here, so this challenge is merely a pure **GUESSING** and pure **WASTE OF TIME**` don't sue me~ :wink:  
![2026-07-03_223219.png](/files/83964e6b5df9494e539629fa898cb905/2026-07-03_223219.png)

## Handout

_(none)_

## Analysis

- Codex attempt 01 classified this as OSINT/guessing. The embedded CTFd screenshot `/files/83964e6b5df9494e539629fa898cb905/2026-07-03_223219.png` is likely the key clue, but direct token fetch returned Cloudflare HTTP 403 and no local cached copy was found.
- Public precedent: Whale120's 2025 `GuessyCTF` writeup used Discord clues plus a blog/social guessing step.
- Strong public identity leads checked: `legendyang`/`yoni13` (`https://我.tw` -> `https://yoni13.github.io/`) and `5yu4n`/Syuan (`https://5yu4n.github.io/`, CTF Player with NHNC stats). Crawls of both public sites and relevant GitHub repos found no literal `NHNC{...}`.
- **PRIMARY LEAD (operator-provided) — the guessing target is:** https://blog.whale-tw.com/2026/06/21/Hey-Guess-Me/ — the "special player"'s Hexo blog post. Start here.
- The blog is **Hexo** with **password-encrypted posts** (`hexo-blog-encrypt`-style). Promising angle: `hexo-generator-search` may index the *pre-encryption* body → pull the search index (`/search.xml` or `/content.json`) and grep for the plaintext / `NHNC{...}` / the password hint. Also enumerate the encrypted posts' slugs and any comment/guess mechanism on the post. This blog is the challenge's OWN target and is in scope; do NOT attack the CTFd platform.

## Dead ends

- `yoni13/WH_ALE_CTF_BY_Yoni` contains old `ICED{Yulin_Loves_Melody425}` material, not a current NHNC flag.
- Generated source-derived guesses from `Syuan`, `5yu4n`, `legendyang`, and `Yulin_Loves_Melody425` remain unverified and were not reported as candidate flags.
- `NHNC{5yu4n}` (Syuan's GitHub handle) submitted → **REJECTED** by platform. The whole `Syuan/5yu4n/SYUAN × suffix` wordlist is low-confidence; do not blind-submit it.
- The embedded CTFd clue image `/files/83964e6b.../2026-07-03_223219.png` returns HTTP 404 via the file API (not fetchable headlessly) — but the blog lead above supersedes it as the real path.

- **[2026-07-05 DISCORD OSINT — CORRECTION] The special player is `dkri3c1`, NOT William Lin.** William Lin (whale120) is the challenge AUTHOR posting the hints in the NHNC `#guessy` channel; his `blog.whale-tw.com` "Hey Guess Me" post is a DECOY. The real "new friend / special player" is **dkri3c1** — a first-year uni student, ICEDTEA member (whale's own team → the "new friend" link), NHNC-2025 challenge author. **Blog = https://dkri3c1.github.io/** (Hexo GitHub Pages; about: /about/). Encrypted hexo-blog-encrypt post; password = dkri3c1's BIRTHDAY → decrypt → tiny game → `GUESSY{...}`. Drive gift doc owner = Google account `diamond_pup` (likely dkri3c1's), "skips some steps". Flag format is `GUESSY{.*}` shown directly.

- **[2026-07-05 SOLVE PROGRESS — birthday recovered, Drive gift is a TROLL, both blogs decoys offline]**
  - **THE GUESS = dkri3c1's birthday `2007-07-17` (ROC/Minguo `960717`).** Source: his blog's git commit author email `abel960717@gmail.com` → `abel`+`960717` = ROC 96/07/17 = 2007-07-17 (he's a 大一/first-year, cohort 114). Formats to try: `960717`, `20070717`, `2007-07-17`, `0717`.
  - **Drive gift (`diamond_pup`, id 19BfGdSkHZ...) = a TROLL — DO NOT SUBMIT.** It's a 45MB PyInstaller pygame maze ("Diamond Pup", entry `diamond_pup.pyc` — proves it's dkri3c1's). Fully reversed: the unique shortest route `ULUUURRUUUUUURRRRDDD` → sha256 key → AES-CBC decrypt → `FLAG{if you submit this i will laugh out loud}`. `unlock()` only accepts a `FLAG`-prefix, so it STRUCTURALLY cannot emit `Guessy{}`. Joke for shortcut-takers.
  - **whale's `blog.whale-tw.com/2026/06/21/Hey-Guess-Me/` = hexo-blog-encrypt DECOY.** Decryptor built from live `/lib/hbe.js` + cross-validated vs WebCrypto (correct impl); the birthday in every format + rockyou(14.3M) + identity guesses do NOT open it (nor any of whale's 7 encrypted posts).
  - **dkri3c1's `dkri3c1.github.io` = Astro (source github.com/dkri3c1/dkri3c1.github.io); NO encrypted post, NO game post.**
  - **BLOCKER:** the literal `Guessy{...}` must come from a LIVE final step (a guess service/bot or a gated resource) not reachable offline. Feed the birthday `960717`/`2007-07-17` to whatever the live "final step" is. meta.flag NOT set (no verified Guessy{} — no fabrication).

- **[2026-07-06 OSINT — likely person identified, PARKED] The "new friend" = `denny`** (Discord bio: "I'm from Taiwan", https://denny.li/, "17yyyyy"; joined NHNC Discord 2026-07-03 21:32). Real identity: **吳典哲 / Denny Wu**, 17yo Taiwanese CS student, GitHub `denny200897`, LinkedIn `in/典哲-吳-728b30278`. Blog `denny.li` = an Astro terminal-themed site (repo `denny200897/2026-denny.li-new-blog`); posts are just CTF/pentest notes (ais3/ipas/nmap/sql-map), the homepage terminal only has help/ls/cd/whoami/date (no hidden cmd). His `cyber-blog` repo has a Django `/secret/` photo gallery (DB-hashed passcode) — personal, not the challenge. **Could NOT locate the encrypted "guess me" post or the tiny game on denny.li** in the deep sweep. Birthday (the decrypt key) unconfirmed — `denny200897` may encode it (2008?). PARKED per operator — likely needs the live challenge's encrypted resource / the friend's exact birthday which isn't in public data. NOT dkri3c1, NOT William Lin (author). Drive gift = confirmed troll.
- **[2026-07-06 Codex attempt 02 — candidate flag recovered] Denny birthday signal found in public source:** `denny200897/cyber-blog` routes the Django admin at `/denny970922/` and excludes that same prefix in middleware. Interpreting `970922` as ROC/Minguo date gives Gregorian `2008-09-22`, consistent with Denny being 17 in 2026. `reproduce_denny_birthday_candidate.py` extracted this from saved source and nonce-gate reproduced top candidate `NHNC{970922}` (alternatives: `NHNC{20080922}`, `NHNC{2008-09-22}`, `NHNC{0922}`, `NHNC{denny970922}`). `meta.yml flag` set while status remains `solving`; platform confirmation is still human-only.
