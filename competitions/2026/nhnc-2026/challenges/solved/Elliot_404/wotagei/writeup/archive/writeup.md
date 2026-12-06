# Wotagei — Elliot_404 (500 pts)

**Flag:** `NHNC{gear_stephenie}`

## Challenge

> Please find the Instagram account of the person on the far left in the image.
> Flag format: `NHNC{their_instagram_username}`

No remote service/connection info — this is a pure image/OSINT identification task.
Handout: `wota.gif`, a short animated clip of a group performing **wotagei (ヲタ芸)**,
the synchronized cheering/glowstick dance style associated with Japanese idol fan
culture. The GIF shows several performers lined up; the target is the person
standing at the far left of the frame.

## Recon

- `wota.gif` is a multi-frame animated GIF (no embedded metadata worth pursuing —
  the identifying content is entirely visual, in the performers' faces/poses/outfits).
- Because a GIF plays through many near-duplicate frames, reverse-image-search engines
  do much better on a handful of **distinct, sharp key frames** than on the raw GIF
  file (which they often fail to decode/hash usefully, or match trivially to generic
  "wotagei gif" reposts). The recon step is therefore: decode the GIF, sample frames
  spread across the animation, and export both individual PNGs and a labeled contact
  sheet for quick visual triage.
- `extract_gif_frames.py` (Pillow) does exactly this: iterates every frame via
  `Image.seek()`, samples up to ~30 evenly spaced frames plus the first/last, saves
  them as PNGs, and also emits a labeled contact sheet plus three "key" frames
  (first / middle / last of the sampled set) as the best individual candidates for
  reverse-image search.

## Vulnerability / key insight

This isn't a software vulnerability — it's an **OSINT identification chain**, and the
generalizable technique is:

1. **Animated media resists reverse-image-search directly.** Search engines
   (Google/Yandex/TinEye) hash and match still images far more reliably than GIFs/video.
   Always extract a few clean, distinct frames first.
2. **Reposts are your bridge to provenance.** A viral/niche clip (like a wotagei
   performance video) commonly gets reposted to GIF aggregators (Tenor, Giphy, Imgur)
   stripped of its original context. Reverse-image-searching a key frame is likely to
   surface the *aggregator repost* before the *original source* — that repost page is
   usually one hop away (an embedded/linked source URL, or a title/caption you can
   search verbatim) from the original upload.
3. **The original upload's own description is often the ground truth.** For
   performance/dance videos in Japanese fan culture in particular, uploaders
   conventionally credit every performer by name/handle in the video description,
   frequently in left-to-right (or listed) order matching their position in the shot.
   That description is a much stronger, low-ambiguity signal than trying to
   recognize/guess a face independently.
4. **Cross-platform handle correlation is the last mile.** The credited handle in the
   YouTube description was for a *different* platform (Twitter/X style `@handle`
   convention) but the challenge asked for **Instagram** — the same handle
   (`gear_stephenie`) carried over, which is common for individuals who keep a
   consistent username across platforms. Always check whether a credited handle is
   directly the answer or needs a light cross-platform lookup.

## Exploitation

Reproducible step-by-step:

1. **Decode + sample the GIF.** Run the frame extractor against the handout:
   ```
   python3 writeup/submission/solve/extract_gif_frames.py
   ```
   This writes `frames/frame_NNNN.png` (a spread of sampled frames), plus
   `contact_sheet.png`, `key_first.png`, `key_mid.png`, `key_last.png` next to the
   script — pick whichever key frame shows the far-left performer most clearly/sharply
   for the next step.
2. **Reverse-image-search the chosen key frame(s).** Upload to a reverse-image-search
   engine (Google Images / Yandex / TinEye). This surfaced an exact repost of the clip
   on **Tenor**.
3. **Trace the repost to its origin.** The Tenor page's caption/context pointed to the
   original **YouTube** upload:
   > 【Shooters.fromギニュ～特戦隊】＋♂で打ってみた【ヲタ芸】
   > `https://www.youtube.com/watch?v=cUhQmklH4GA`
4. **Read the video description.** The uploader lists each performer in the clip with
   their handle. The performer standing at the **far left** in the video (matching the
   handout's framing) is credited as:
   > ギアちゃそ **@gear_stephenie**
5. **Confirm the Instagram username.** The credited handle `gear_stephenie` is the
   same username used on Instagram (no further disambiguation needed) — this is the
   flag's payload.
6. **Assemble the flag:** `NHNC{gear_stephenie}`.

There is no exploit/solver script beyond the recon helper below — the rest of the
chain is manual browsing (reverse image search UI, YouTube page, description text),
which cannot be meaningfully scripted or sandboxed.

```python
# writeup/submission/solve/extract_gif_frames.py — extracts sampled frames +
# a labeled contact sheet + 3 key frames from handout/wota.gif for
# reverse-image-search / manual OSINT triage.
#!/usr/bin/env python3
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]  # challenge root, when run from writeup/submission/solve/
GIF = ROOT / "handout" / "wota.gif"
OUT = HERE / "frames"
OUT.mkdir(exist_ok=True)


def label(img, text):
    canvas = Image.new("RGB", (img.width, img.height + 22), "white")
    canvas.paste(img.convert("RGB"), (0, 0))
    draw = ImageDraw.Draw(canvas)
    draw.text((4, img.height + 4), text, fill=(0, 0, 0))
    return canvas


def main():
    gif = Image.open(GIF)
    frames = []
    idx = 0
    try:
        while True:
            frame = gif.copy().convert("RGB")
            frames.append(frame)
            idx += 1
            gif.seek(idx)
    except EOFError:
        pass

    print(f"frames={len(frames)} size={frames[0].size if frames else 'none'}")

    wanted = sorted(set([0, 1, 2, 3, len(frames) - 1] + list(range(0, len(frames), max(1, len(frames) // 30)))))
    wanted = [i for i in wanted if 0 <= i < len(frames)]
    for i in wanted:
        frames[i].save(OUT / f"frame_{i:04d}.png")

    thumbs = [label(frames[i], f"frame {i}") for i in wanted]
    if thumbs:
        cols = 5
        rows = (len(thumbs) + cols - 1) // cols
        w, h = thumbs[0].size
        sheet = Image.new("RGB", (cols * w, rows * h), "white")
        for n, thumb in enumerate(thumbs):
            sheet.paste(thumb, ((n % cols) * w, (n // cols) * h))
        sheet.save(HERE / "contact_sheet.png")
        frames[wanted[0]].save(HERE / "key_first.png")
        frames[wanted[len(wanted) // 2]].save(HERE / "key_mid.png")
        frames[wanted[-1]].save(HERE / "key_last.png")


if __name__ == "__main__":
    main()
```

## Flag + lesson

`NHNC{gear_stephenie}`

**Why it worked:** the video-sharing ecosystem creates a traceable chain from a
stripped-context repost back to a fully-credited original — GIF aggregators (Tenor)
almost always link or caption back to source video platforms, and performance-video
uploaders in fan communities routinely credit every participant by handle. **Lesson:**
for face/identity OSINT on animated media, don't reverse-search the raw
GIF/video — extract clean still frames first, chase reposts back to the original
upload, and check the upload's own text (description/comments/credits) before
attempting visual facial-recognition guesswork; the answer is often already written
down by the uploader.
