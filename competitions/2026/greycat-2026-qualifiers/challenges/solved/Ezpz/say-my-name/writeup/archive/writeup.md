---
title: "Say My Name - misc"
date: "2026-05-30"
---

# Say My Name · misc · 444 pts

**Flag:** `grey{bibble}`

## Challenge

The prompt asked for the name of the new alien whose face appears across GreyCTF 2026 branding. The flag format was `grey{...}`, with lowercase content.

## Recon

The obvious logo assets were checked first:

- `greyctf2026-logo-transparent.svg`
- `greyctf2026-logo-transparent.png`
- `https://ctf.nusgreyhats.org/logo.png`

The SVG metadata was generic Inkscape output: layer names were defaults such as `Layer 1`, there were no useful `title` or `desc` values, and the embedded PNGs did not carry name-bearing metadata. The PNGs likewise had only standard chunks and an Inkscape software tag.

The CTFd homepage cache only named the old generic mascot, GreyCat, which was not the answer. Several plausible false leads were rejected: `greymatter`, `eri`, `greycat`, and `grey_matter`.

## Key Insight

The prompt said the alien's face was "all over GreyCTF 2026", so the right source did not have to be inside the static logo file. It could be in event promotional material using the same mascot. The official NUS Greyhats Telegram announcement for GreyCTF 2026, `https://t.me/nusgreyhats/415`, contained a 31-second promo video.

Extracting frames from the video showed the answer in the final seconds. The last title card displays the mascot logo, the text `Stand Ready For My Arrival`, and the name `BIBBLE` under the mascot.

## Reproduction

The relevant media was fetched from Telegram's public embed page:

```bash
curl -Ls 'https://t.me/nusgreyhats/415?embed=1&mode=tme'
```

The embed HTML includes the MP4 URL. After downloading it, extracting one frame per second made the final title card visible:

```bash
ffmpeg -i telegram_415_1.mp4 -vf fps=1,scale=1280:-1 frames/frame_%03d.png
```

Frame 29 through frame 31 show the title card clearly enough to read the name as `BIBBLE`.

## Flag & Lesson

The challenge note says the flag must be lowercase, so `BIBBLE` becomes:

```text
grey{bibble}
```

For OSINT-style mascot questions, static asset metadata is worth checking, but promotional media can be the actual source of truth when the prompt says the face appears across the event branding.
