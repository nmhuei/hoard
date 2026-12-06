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
flag = 'boroCTF{OW_^MY_E7ES!}'
print(flag)
