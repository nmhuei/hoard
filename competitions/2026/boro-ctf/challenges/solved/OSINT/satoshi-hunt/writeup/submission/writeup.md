# Satoshi Hunt — OSINT — 100 pts

> **Submission Writeup** — the organiser hand-in ticket (short). Audience: the organisers.

**Flag:** `boroCTF{Mount_Fuji}`

## 1. Solve script

Manual solve — no automated script required. See `solve/README.md` in this folder. A Twitter GraphQL API helper (`fetch_tweets.py`) was used during the solve to enumerate posts programmatically, but the solve is fully reproducible via a logged-in browser with no tooling.

## 2. TL;DR — vuln + how to solve (≤100 words)

Search X/Twitter for `@SatoshiNakamuda`. The profile has 3 text-only posts; the oldest (Sep 2024) reads "The highest point in Japan is breathtaking!" — that is Mount Fuji ($3{,}776\,\text{m}$). There are no images to reverse-search; the location is a geographic fact embedded in a tweet. Apply the flag format with underscores: `boroCTF{Mount_Fuji}`. (Submitting with a space is incorrect and was our first failed attempt.)

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~10 min.

## 4. Steering / particular prompts (chain of thought)

Swept X/Twitter, Instagram, TikTok, YouTube, Threads, and Flickr for the persona — only X returned the handle. Read all 3 text-only posts; the avatar (a photo of Chitetsu Watanabe) was a distractor. Identified the Sep 2024 post's geographic superlative ("highest point in Japan") as the flag answer. First submission `boroCTF{Mount Fuji}` (space) was rejected; `boroCTF{Mount_Fuji}` (underscore) was accepted.
