#!/usr/bin/env python3
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'solve'/'attempt-gpt-03'))
from meta_decode import extract_meta, init_evm_to_first_valid_boundary, decode_record
chal=int(sys.argv[1]) if len(sys.argv)>1 else 1
ops={int(x,0) for x in sys.argv[2:]} if len(sys.argv)>2 else None
code,meta=extract_meta(chal)
base=init_evm_to_first_valid_boundary(chal,code,meta,b'\0'*16,max_steps=50000000)
for y in range(0,meta.pc_limit,16):
 v,off,fs,h=decode_record(code,base,meta,y)
 if ops is None or fs[0] in ops:
  print(f'{y:06x} op={fs[0]:03x} h={h:08x} f='+' '.join(f'{x:04x}' for x in fs))
