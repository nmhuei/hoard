---
model: claude-opus-4-8
approach: OSINT — identify the referenced media + its date
outcome: IDENTIFIED channel (shinywr) but exact date NOT landed; 5 wrong submissions
---

## Notes

Challenge text: "💎 140 is NOTHING. oh wait. those aren't hours... Doesn't count that's
impossible! We need to go big or go home! These times are too little. Find the date of mdhdlimv2"
Format: boroCTF{month/day/year}. Offline, no handout. Author byline: ForeverFlames (a candle
YouTube channel — appears to just be the CTF author handle, irrelevant to puzzle).

### Solved sub-steps
- 💎 + "hours/times/go big" + "mdhd" (MP4 media-header atom that holds DURATION) → the YouTube
  channel **@shinywr** (channel id UC747kxnP5gZY2pvy3FsDkFw), famous for videos with impossible
  glitched durations. The challenge's leading 💎 matches shinywr's video whose TITLE is literally 💎.
- shinywr videos (Wikitubia + RSS, exact):
  - "294 HOURS IN 1 VIDEO"  fpw1SADjJt8  uploaded 2025-10-27
  - 💎 (= "1,234,567 hours 30 min" ≈ 140 years, the viral one, 7.5M views)  ny2S_jYomUw
    uploaded 2026-01-05T06:31:21Z (YouTube displays "Jan 5, 2026"; PT = Jan 4)
  - "150 HOURS IN 1 SHORT"  a8sxKPMQSCI  uploaded 2026-01-08
  - "1,796,239,888 HOURS IN 1 VIDEO" (premiere set 2026-01-12, never premiered) — DELETED
  - "5,000,000,000,000 HOURS IN 1 PLAYLIST" (2026-01-12) — DELETED
- "140 is NOTHING" = the 1,234,567-hour ≈ 140-year 💎 video. "those aren't hours" = the glitch.
  "go big or go home, these times are too little" = escalate to the biggest.
- mdhd creation_time of the YouTube-served 💎 file = all ZERO (YouTube re-encodes, handler
  "produced by Google Inc.") → file-date theory dead.

### Wrong submissions (5/10 used)
1. boroCTF{1/5/2026}  — 💎 upload date (UTC/displayed)            INCORRECT
2. boroCTF{1/4/2026}  — 💎 upload date (US-Pacific local)         INCORRECT
3. boroCTF{12/2/2026} — 1,796,239,888 as Unix timestamp (UTC)     INCORRECT
4. boroCTF{1/12/2026} — biggest video premiere date              INCORRECT
5. boroCTF{12/3/2026} — 1,796,239,888 as Unix ts (GMT+8)          INCORRECT

### Untried candidates (ranked)
- boroCTF{10/27/2025} — first/original 294-hour video upload date
- boroCTF{1/8/2026}   — 150-hour short upload date
- boroCTF{7/30/2023}  — shinywr channel creation date
- A different exact "billion-hour" figure read as a timestamp (sources differ: 1,796,239,888 vs
  1,796,238,888; both → Dec 2 UTC / Dec 3 GMT+8, both tried)

### Open question
The token "mdhdlimv2" did not decode (Caesar/Atbash/Affine/Vigenère/keyboard/Dvorak/base-N) to any
word, handle, or video ID. It reads thematically as "mdhd" (duration atom) + "lim"(it) + "v2". Which
specific shinywr video/date it pins is still unresolved.

### UPDATE — 8/10 attempts used, ALL incorrect (2 left, NOT spending without steer)
Wrong so far: 1/5/2026, 1/4/2026 (💎 upload UTC/PT) · 12/2/2026, 12/3/2026 (1,796,239,888 as
Unix ts, UTC/GMT+8) · 1/12/2026 (1.7B premiere date) · 1/15/1970, 1/15/1904 (1,234,567 as seconds,
Unix/mdhd-epoch) · 9/9/2001 (billennium = 1e9 sec, the "1 billion hour" videos).

CONFIRMED beyond doubt: channel = @shinywr; the challenge's 💎 = shinywr's video literally titled 💎
(= "1,234,567 hours 30 min" ≈ 140 years, uploaded 2026-01-05). Exact shinywr facts (Wikitubia+RSS):
  294 HOURS (fpw1SADjJt8) 2025-10-27 · 💎/1,234,567h (ny2S_jYomUw) 2026-01-05 ·
  150 HOURS SHORT (a8sxKPMQSCI) 2026-01-08 · "1,796,239,888 HOURS" premiere set 2026-01-12 (deleted)
  · 5-trillion-hr playlist 2026-01-12 (deleted). mdhd creation_time on YouTube files = 0 (1904-01-01).

Remaining un-tried candidates (all low confidence):
  - 1/1/1904  (the mdhd creation_time field literally = 0 = epoch 1904-01-01)
  - 11/3/2110 (💎 full duration 4,444,443,000 s as Unix timestamp)  / 11/1/2044 (same, 1904 epoch)
  - 12/1/1960 (1,796,239,888 s since 1904 / mdhd epoch)
  - 10/27/2025 (first video) / 1/8/2026 (the short)
The token "mdhdlimv2" never decoded to any word/handle/ID/clean-timestamp.
