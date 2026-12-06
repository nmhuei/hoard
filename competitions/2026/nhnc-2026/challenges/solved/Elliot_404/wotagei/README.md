# Wotagei  ·  Elliot_404 · 500 pts

## Challenge

Please find the Instagram account of the person on the far left in the image.  
Flag format: `NHNC{their_instagram_username}`

## Handout

- `wota.gif`

## Analysis

- OSINT chain (solved via Codex, operator-verified). Reverse-image-searched frames extracted from `wota.gif` → located an exact Tenor repost → traced to the original YouTube video **【Shooters.fromギニュ～特戦隊】＋♂で打ってみた【ヲタ芸】** (`https://www.youtube.com/watch?v=cUhQmklH4GA`).
- The YouTube description lists the performers with handles. The **far-left** performer is `ギアちゃそ@gear_stephenie` → Instagram username `gear_stephenie`.
- Flag = `NHNC{gear_stephenie}`.
