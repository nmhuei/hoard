#!/usr/bin/env python3
"""Eschew (boroCTF Forensics): the diagonal 'waveform' is rotated/sheared ITALIC CURSIVE TEXT.
Rotate band to horizontal, squish horizontally to merge anti-aliasing stripes -> readable cursive flag."""
from PIL import Image
import numpy as np

a = Image.open('../../handout/eschew.png').convert('L')
big = a.resize((a.width*12, a.height*12), Image.LANCZOS)     # supersample
rot = big.rotate(-(180-116.48), resample=Image.BICUBIC, expand=True, fillcolor=255)  # axis 116.48deg -> horizontal
arr = np.array(rot); ik = (255-arr).astype(float)
yy, xx = np.nonzero(ik > 15)
band = ik[yy.min():yy.max()+1, xx.min():xx.max()+1]          # ~13px-native-tall text band
ch, cw = band.shape
# squish horizontally so AA stripes average out and glyphs appear:
sqb = np.array(Image.fromarray((255-band).astype(np.uint8)).resize((180, ch), Image.LANCZOS))
Image.fromarray(sqb).resize((180*4, ch*3), Image.LANCZOS).save('smooth_180.png')
print('wrote smooth_180.png  ->  reads cursive  boroCTF{ ... is ... }')
