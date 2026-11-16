exec(open('spine_probe.py').read().split('for root,name')[0])
from collections import Counter
from itertools import pairwise

def trace(root):
 out=[]
 def rec(u):
  out.append(local[u])
  for v in calls[u]:rec(v)
 rec(root)
 state=0;states=[]
 for n in out:
  state ^=n;states.append(state)
 return bytes(out),bytes(states)

for name,root in [('AZURE',0x52b00),('DB',0x5ae60),('DOG',0x5c5a0),('FLAG',0x6aa00)]:
 out,states=trace(root)
 print(name,'operations',len(out),'end checksum',hex(states[-1]))
 for seq in (b'dog',b'god',b'FortID{',b'{DI troF'[::-1],b'FLAG{',b'flag{'):
  print('pattern',seq,'xor vals index',out.find(seq),'running state index',states.find(seq),'reverse state index',states.find(seq[::-1]))
 print('running states ASCII longest')
 import re
 print(sorted([(len(m.group()),m.start(),m.group()) for m in re.finditer(rb'[ -~]{3,}',states)],reverse=True)[:10])
 print('operation ASCII longest')
 print(sorted([(len(m.group()),m.start(),m.group()) for m in re.finditer(rb'[ -~]{3,}',out)],reverse=True)[:5])
