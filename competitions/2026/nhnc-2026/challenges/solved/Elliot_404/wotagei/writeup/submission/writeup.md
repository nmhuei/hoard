# Wotagei — Elliot_404

**Flag:** `NHNC{gear_stephenie}`

## 1. Solve script
`writeup/submission/solve/extract_gif_frames.py` — decodes `handout/wota.gif` and
exports sampled frames + a labeled contact sheet + three key frames, so the far-left
performer can be reverse-image-searched from a clean still instead of the raw GIF.
Everything after this (reverse image search, following the Tenor repost to the
original YouTube video, reading the credited handle) is manual browsing OSINT, not
scriptable.

## 2. TL;DR (≤100 words)
`wota.gif` shows a wotagei group performance. Extracted clean key frames from the GIF
(reverse image search handles stills far better than animated GIFs), reverse-searched
them to an exact **Tenor** repost, which traced back to the original **YouTube**
upload (`watch?v=cUhQmklH4GA`). The uploader's description credits every performer by
handle; the far-left performer is listed as `ギアちゃそ@gear_stephenie`. That handle
carries over as their Instagram username, giving `NHNC{gear_stephenie}`.

## 3. Model + time
Solved via a Codex session (model `gpt-5.5`), single attempt, operator-verified
accepted on the platform. Wall-clock: one focused OSINT session (frame extraction +
reverse image search + manual trace), well under an hour.

## 4. Steering / prompts
None beyond the original challenge prompt — the OSINT chain (frame extraction →
reverse image search → Tenor → YouTube → description credit) was found autonomously
in that session; the operator verified and submitted the flag.
