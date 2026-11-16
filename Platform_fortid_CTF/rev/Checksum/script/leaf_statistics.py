#!/usr/bin/env python3
"""Measure the anomaly in symbol identifiers for zero-outdegree checksum functions."""
import re
import subprocess
from collections import Counter
from pathlib import Path
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

binary=Path(__file__).with_name('checksum')
symbols={}
for m in re.finditer(r'^([0-9a-f]+) [tT] checksum::checksum_([0-9a-f]{40})_', subprocess.check_output(['nm','-C',str(binary)],text=True),re.M):
 symbols[int(m.group(1),16)]=m.group(2)
code=binary.read_bytes();dis=Cs(CS_ARCH_X86,CS_MODE_64)
leaves={};edges={}
for addr,hash_text in symbols.items():
 xorval=0; targets=[]
 for ins in dis.disasm(code[addr-0x1000:addr-0x1000+160],addr):
  if ins.mnemonic=='ret':break
  if ins.mnemonic=='xor' and ins.op_str.startswith('byte ptr [rdi]'):
   xorval^=int(ins.op_str.rsplit(',',1)[1],16)
  if ins.mnemonic=='not' and ins.op_str=='byte ptr [rdi]':xorval^=0xff
  if ins.mnemonic=='call' and int(ins.op_str,16) in symbols:
   targets.append(int(ins.op_str,16))
 edges[addr]=targets
 if not targets:leaves[addr]=(hash_text,xorval)

print('Functions:',len(symbols),'leaves:',len(leaves))
print('Unique byte-values among leaves:',len(set(v for _,v in leaves.values())))
print('Leaves with leading zero:',sum(h.startswith('0') for h,v in leaves.values()))
print('Other functions with leading zero:',sum(h.startswith('0') for a,h in symbols.items() if a not in leaves))
indegree=Counter(b for a,targets in edges.items() for b in targets)
print('Representative (byte, indegree, first 4 hex digits):')
for addr,(h,v) in list(leaves.items())[:12]:
 print(f'  {v:02x} {indegree[addr]:3d} {h[:4]}')
