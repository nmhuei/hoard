#!/usr/bin/env python3
from pathlib import Path
import re, itertools, sys
try:
    from PIL import Image
except ImportError:
    print('PIL not installed'); sys.exit(0)
ROOT=Path(__file__).resolve().parents[2]
img=Image.open(ROOT/'handout/captured-live/Mutsumi.ico').convert('RGB')
W,H=img.size
pix=list(img.getdata())
flag_re=re.compile(rb'(NHNC|grey|flag|CTF)\{?|itsneversun|WELCOME',re.I)
print('image',W,H,'pixels',len(pix))
def bits_to_bytes(bits, msb=True):
    out=bytearray()
    for i in range(0,len(bits)//8*8,8):
        v=0
        chunk=bits[i:i+8]
        if msb:
            for b in chunk: v=(v<<1)|b
        else:
            for j,b in enumerate(chunk): v|=b<<j
        out.append(v)
    return bytes(out)
orders=[('RGB',(0,1,2)),('R',(0,)),('G',(1,)),('B',(2,)),('BGR',(2,1,0))]
# row-major and column-major first 200k bytes equivalent bits
for bit in range(1):
  for name,chs in orders:
    bits=[]
    for px in pix:
      for c in chs: bits.append((px[c]>>bit)&1)
    for msb in [True,False]:
      data=bits_to_bytes(bits,msb)[:200000]
      m=flag_re.search(data)
      printable=sum(32<=x<127 or x in (9,10,13) for x in data[:10000])/10000
      print('row',name,'bit',bit,'msb' if msb else 'lsb','printable',round(printable,3),'match',m.group(0)[:80] if m else None)
# all bitplanes per channel quick suspicious
