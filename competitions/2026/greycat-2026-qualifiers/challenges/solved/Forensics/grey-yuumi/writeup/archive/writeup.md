---
title: "Grey Yuumi — forensics"
date: "2026-05-30"
---

# Grey Yuumi · forensics · 799 pts

**Flag:** `grey{yuum1logg3r_4ttach3d}`  ("yuumi logger attached")

Author: **x44ylan** · 1000 pts · 0 solves at submission time.

## Challenge

> why u wanna capture my league gameplay? p.s. alt-tabbed out to draw some cats.

Handout `grey_yuumi.tar.gz` (18 MB) -> two files:

- `grey_yuumi.pcapng` (84 MB) — a USB capture of the gameplay session (mouse HID reports).
- `grey_yuumi.rofl` (12 MB) — a League of Legends replay file.

## Recon — two artifacts, one decoy

The hint has two halves. **"alt-tabbed out to draw some cats"** points at the pcapng:
reconstructing the mouse cursor strokes from the HID `dx/dy` deltas yields doodles of
cats/animals — and **no flag text**. That is the decoy ("draw some cats" = the cats are a
red herring). The flag lives in the `.rofl`, traced by the **champion's in-game movement
path** — i.e. the player walked their champion around to *handwrite* the flag.

## The `.rofl` container (hand-rolled, mimics Riot ROFL)

It is **not** a stock Riot replay (those Blowfish-encrypt their chunks and the inner packet
format is undocumented). The author hand-rolled a look-alike container that is fully
recoverable offline:

```
0x00  "RIOT" 02 00                      magic
0x0F  "16.10.776.5552"                  ASCII game version
...   [decomp u32][comp u32] + zstd frame, x81           (magic 28 b5 2f fd)
      each frame followed by a 9-byte descriptor [prevId u32][thisId u32][type u8]
      type 1 = CHUNK (delta), type 2 = KEYFRAME (snapshot), type 4 = header blob
tail  [metadata JSON][u32 json_len]     gameLength=1583925ms, lastGameChunkId=55,
                                        lastKeyFrameId=27, statsJson (10 champs, no Yuumi)
```

Decompress each zstd frame -> 81 frames. The frame index pattern (mod 3) is:

| idx % 3 | role | size | stored form |
|---|---|---|---|
| 1 (f01,f04,f07,...,f79) | **small chunk** (periodic, 60 s apart) | ~135–260 KB | **plaintext** |
| 2 (f02,f05,...) | big chunk | ~1.3 MB | **XOR 0x1d** obfuscated |
| 0 (f03,f06,...) | keyframe snapshot | ~1.3 MB | **XOR 0x1d** obfuscated |

**De-obfuscation:** the obfuscation is a trivial single-byte **XOR 0x1d** (it replaces Riot's
real per-patch movement obfuscation). The small periodic chunks are stored *plaintext*; the
big chunks + keyframes are XOR'd (their plaintext is zero-heavy, so after `^0x1d` ~60 % of
bytes are `0x00`). The small chunks carry a **float32 game-time** in their header that reads
as exactly `0.0 / 60.0 / 120.0 / 180.0 ...` — a clean check that the plaintext decode is right.

> **Gotcha that cost the prior attempts:** scratch copies of the decompressed frames had been
> saved *already de-obfuscated*, then later scripts XOR'd them **again** — re-obfuscating the
> clean small chunks into noise. Every position/waypoint scan then hit garbage. The fix is to
> re-extract from the `.rofl` and normalise: small chunks as-is, big chunks/keyframes `^0x1d`.

## Champion positions are int16, in Summoner's Rift coords

LoL champion positions are signed **int16** `(x, z)` map coordinates (range ~ 0...14820). A
sanity "oracle" on the **spawn chunk** (t = 0, every object at a fixed known SR position)
confirms the decode: scattering in-range adjacent-int16 pairs reproduces the map — the **red
fountain** appears at ~ `(14683, 14683)` and points cluster along the corner-to-corner mid
lane (x ~ z). So absolute int16 `(x, z)` is the right coordinate encoding.

## The key trick — plot each chunk's path *separately*

The flag is the **champion movement path**, but it must be read **per chunk, not
accumulated**. Each ~60-second periodic chunk records that interval's champion positions; the
player handwrote one fragment of the flag per chunk. Concatenating *all* positions into one
plot just yields a tangle — the win is to render **one chunk at a time** and read the
handwriting:

```
chunk 1 :  grey{y      (the "{" drawn loosely, xi-like)
chunk 2 :  uum1
chunk 3 :  logg3r_
chunk 4 :  4ttach
chunk 5 :  3d}
```

Reading the fragments in order and concatenating:

```
grey{ + yuum1 + logg3r_ + 4ttach + 3d}  =  grey{yuum1logg3r_4ttach3d}
```

i.e. **"yuumi logger attached"** — the joke being a *Yuumi* logger that "attaches" (Yuumi is
the cat champion that attaches to allies; the challenge name and the "capture my league
gameplay" framing are the tell).

## Flag

```
grey{yuum1logg3r_4ttach3d}
```

## Notes / attribution

- Solved by the operator by plotting the per-chunk champion movement path and reading the
  handwritten fragments.
- This session independently established the container layout, the **XOR 0x1d** de-obfuscation,
  the double-XOR contamination bug that had been poisoning earlier scans, and validated that
  positions decode as int16 SR coordinates via the spawn-fountain oracle. The exact
  per-record position field of the custom position-broadcast format was not fully reversed
  here — the per-chunk handwriting render is the operator's.
- Dead ends ruled out with evidence: the pcapng mouse drawing (cats, decoy); float32 keyframe
  coordinates; accumulating all positions into a single plot.
