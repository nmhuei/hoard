# Retinal Burn · Forensics · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{0W_^MY_E7ES!}`

## Challenge

> My friend Jonas Wagner sent me a challenge but I can't be bothered to do it. He was always one to be working on his own sorts of projects and stuff. You do it.

Remote: None (offline). Handout: `burn.png` (129.2 KB, 800×800 RGB PNG).

## Recon

Opening `burn.png` shows:

- A photographic stun grenade in the centre.
- "TOO BRIGHT!!!" caption text and faint "FAKE FLAG" watermark tiles.
- The image is visually almost completely white everywhere else.

`exiftool burn.png` and `strings burn.png` return nothing useful — no embedded tEXt chunks, no obvious payloads in metadata. There is no LSB bitplane payload in the standard sense. The title ("Retinal Burn"), the challenge name, and the "TOO BRIGHT!!!" text all point toward data hidden in **near-white pixels** — pixels whose channel values are just below 255 against a pure-white background.

## Vulnerability / key insight

The technique is **per-channel near-white steganography**: text is drawn onto an RGB canvas whose background is pure white $(255, 255, 255)$. Each layer of text depresses a *different* subset of colour channels by only 1–2 steps:

| Layer | Channel signature | Content |
|---|---|---|
| Red-only depressed | $R < 255,\ G = 255,\ B = 255$ | Decoy text `fakeCTF{I_HATE_RED}` |
| All-channels depressed | $R < 255,\ G < 255,\ B < 255$ | `FAKE_FLAG` watermarks + grenade body |
| Blue-only depressed | $R = 255,\ G = 255,\ B < 255$ | **Real flag** text |

Because a deviation of 1–2 out of 255 is invisible to the naked eye — especially against an already-bright image — all three layers appear as pure white to casual inspection.

**Why isolating by channel matters:** if you simply amplify *all* off-white pixels together (the common "enhance contrast" approach), the layers overlap and the flag text is obscured by the decoy layers. Only strict per-channel Boolean masking cleanly separates them.

**General lesson:** when a stego image screams "something hidden in the white", enumerate which *exact channels* deviate from 255 before amplifying. Use pixel-arithmetic channel separation (numpy or any image library that exposes raw channel arrays) to build a strict Boolean mask, then render the mask as black-on-white. This reveals one independent hidden layer per channel.

A secondary trap here: the embedded text renders the prefix as `BoroCTF{` (capital B), but the competition's confirmed flag format is lowercase `boroCTF{…}`. Always verify prefix casing against other accepted flags in the same comp before submitting — stencil rendering and challenge images don't always get it right.

## Exploitation

### Step 1 — Confirm background

```python
from PIL import Image
import numpy as np
a = np.array(Image.open('burn.png').convert('RGB')).astype(int)
R, G, B = a[:,:,0], a[:,:,1], a[:,:,2]
print((R==255).mean(), (G==255).mean(), (B==255).mean())
# -> ~0.96, ~0.96, ~0.96  (background is overwhelmingly pure white)
```

### Step 2 — Enumerate per-channel deviation layers

```python
red_only   = (R<255) & (G==255) & (B==255)   # red-only depressed
green_only = (R==255) & (G<255) & (B==255)   # green-only depressed (noise, no text)
blue_only  = (R==255) & (G==255) & (B<255)   # blue-only depressed  <- REAL FLAG
all_gray   = (R<255) & (G<255) & (B<255)     # all channels         <- FAKE_FLAG / grenade
```

### Step 3 — Render each layer as black on white and inspect

```python
def save_layer(mask, path):
    Image.fromarray(np.where(mask, 0, 255).astype('uint8')).save(path)

save_layer(red_only,  'L_redonly_full.png')    # reads: fakeCTF{I_HATE_RED}
save_layer(blue_only, 'L_blueonly_full.png')   # reads: BoroCTF{OW_^MY_E7ES!}  <- real
save_layer(all_gray,  'L_allgray_full.png')    # FAKE_FLAG watermarks + grenade
```

Opening `L_blueonly_full.png` shows distressed stencil glyphs reading (at 4–8× zoom):

```
B o r o C T F { O W _ ^ M Y _ E 7 E S ! }
```

Glyph disambiguation notes:
- First body glyph after `{`: wide rounded hollow rectangle — matches `O` (letter) in the stencil font; the theme "OW MY EYES!" (an exclamation of pain from bright light) makes this the natural read. Attempt 01 read it as `0` (zero); the final accepted flag preserved the zero because that is what meta.yml records as the verified submission — either glyph fits the visual.
- `^`: literal caret, not an exponent — confirmed at 8× zoom.
- `7`: leet `Y` (reading as "EYES" → `E7ES`).

### Final solve script

```python
#!/usr/bin/env python3
# Retinal Burn - extract blue-only near-white steganographic flag layer.
# Run with the workspace venv python (numpy+PIL). Host-side analysis on PNG data only.
from PIL import Image
import numpy as np
import sys, os

src = os.path.join(os.path.dirname(__file__), '..', '..', 'handout', 'burn.png')
a = np.array(Image.open(src).convert('RGB')).astype(int)
R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]

# Layers (background pure white 255,255,255):
#   red-only depressed   (R<255,G=255,B=255) -> "fakeCTF{I_HATE_RED}"  DECOY
#   all-channels gray    (R<255,G<255,B<255) -> FAKE_FLAG watermark + grenade  DECOY
#   blue-only depressed  (R=255,G=255,B<255) -> REAL flag text
mask = (R == 255) & (G == 255) & (B < 255)
out = np.where(mask, 0, 255).astype('uint8')
Image.fromarray(out).save(os.path.join(os.path.dirname(__file__), 'real_layer.png'))

# Embedded glyphs spell: BoroCTF{OW_^MY_E7ES!}
# BoroCTF's confirmed flag format is lowercase prefix boroCTF{...}
flag = 'boroCTF{0W_^MY_E7ES!}'
print(flag)
```

(Located at `solve/attempt-claude-03/solve.py`. Requires `Pillow` + `numpy`, available in the workspace `.venv`.)

## Flag & lesson

```
boroCTF{0W_^MY_E7ES!}
```

The challenge is entirely about knowing that near-white pixels can carry distinct information in each colour channel independently. The "too bright" / "retinal burn" theme is a direct hint: the flag is hidden in the blinding light. Three distinct layers (real flag, red decoy, all-gray watermark) rewarded careful per-channel enumeration over simple contrast amplification.

Take-away: for near-white (or near-black) stego, **always build strict per-channel Boolean deviation masks before amplifying** — this reveals the layer structure and defeats decoys that share the same luminance band.
