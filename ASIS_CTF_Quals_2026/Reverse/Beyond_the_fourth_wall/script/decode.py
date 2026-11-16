import re
from pathlib import Path
s=Path('/home/light/Workspace/CTF/ASIS_CTF_Quals_2026/Reverse/Beyond_the_fourth_wall/challenge/Beyond/scouting_report.c').read_text(errors='ignore')
items=[(m.group(1).count('w')%2,len(m.group(2))) for m in re.finditer(r'\(void\)\(([^)]*)\);/\*(x+)\*/',s)]
for name,a in [('parity',[x[0] for x in items]),('comment',[x[1] for x in items])]:
 for rev in (False,True):
  out=bytearray()
  for i in range(0,len(a)-7,8):
   c=a[i:i+8]
   if rev:c=c[::-1]
   out.append(sum((b&1)<<j for j,b in enumerate(c)))
  print(name,rev,out[:100])
  try: print(out.decode('latin1'))
  except: pass
# group comments as 3/7/11/15 -> 2 bits
for rev in (False,True):
 out=[]
 vals=[x[1]//4-1 for x in items]
 for i in range(0,len(vals)-3,4):
  c=vals[i:i+4]
  if rev:c=c[::-1]
  out.append(sum((b&3)<<(2*j) for j,b in enumerate(c)))
 print('4x2',rev,bytes(out[:100]))
