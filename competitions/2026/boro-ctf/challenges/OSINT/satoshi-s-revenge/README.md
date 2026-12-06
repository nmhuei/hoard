# Satoshi's Revenge

- **Category:** OSINT · **Points:** 300 · **CTFd id:** 150

## Challenge

Satoshi is back for revenge... Through a cryptic message he said the following: My soul is empty, my name too. 1228 is where I lay, yet I keep on pushing. We have no clue what this means, but we are scared. THIS CHALLENGE HAS NO RELATION TO THE OTHER CHALLENGES, JUST SHARES A NAME. Flag format: boroCTF{...}

**Remote:** None (offline)

## Handout

None (offline) — no distributed files.

## Analysis

Riddle solved through several hops: "My soul is empty, my name too" → X persona @soulfullybinded (display "pleasereleasemysoul"); "yet I keep on pushing" → Brainfuck. Its single post is a rendered-Brainfuck image, decoded (custom glyph-grid OCR) to: "Im glad we made an agreement, Satoshi. Keep the secret and you'll keep your soul. Just bring me the head of good ol' Sid and you're done." Bio pointers ("First Words", the lone @tiktok_us follow, cursed-tape/The-Ring motif) extracted.

**Stuck at comp close:** genuinely blocked at the "find Sid" hop after 4 grind rounds — exhausted X / TikTok (55+ handles + logged-in content search) / GitHub / YouTube / Instagram / web. The author reserved empty challenge-name squats (@satoshisrevenge2) but planted no content node for "Sid", and "1228 is where I lay" never resolved to a handle/address. The bridge from "good ol' Sid" to a concrete account is not present in accessible public data (inside/ARG reference or login-gated). No flag fabricated.
