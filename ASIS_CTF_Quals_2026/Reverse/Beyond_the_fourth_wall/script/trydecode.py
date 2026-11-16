import re,itertools
s=open('/home/light/Workspace/CTF/ASIS_CTF_Quals_2026/Reverse/Beyond_the_fourth_wall/challenge/Beyond/scouting_report.c').read()
lines=s.splitlines()
arr=[]
for l in lines:
 m=re.search(r'\(void\)\((.*?)\).*?/\*(x+)\*/',l)
 if m:
  expr=m.group(1); xs=len(m.group(2)); ws=expr.count('w')
  arr.append((xs,ws))
print('n',len(arr))
# try x length -> 2 bits and w parity/count -> bits
for use in range(4):
 bits=''
 for x,w in arr:
  bits += format({3:0,7:1,11:2,15:3}[x],'02b')
 if use==0:
  out=bits
 elif use==1:
  out=''.join(format(w-1,'03b') for x,w in arr)
 else:
  out=''.join(format({3:0,7:1,11:2,15:3}[x],'02b')+format(w-1,'03b') for x,w in arr)
 for rev in (False,True):
  b=out[::-1] if rev else out
  for off in range(8):
   o=''.join(chr(int(b[i:i+8],2)) for i in range(off,len(b)-7,8))
   if 'ASIS' in o or 'FLAG' in o or 'flag' in o:
    print('FOUND',use,rev,off,o[o.find('ASIS')-20:o.find('ASIS')+100])
