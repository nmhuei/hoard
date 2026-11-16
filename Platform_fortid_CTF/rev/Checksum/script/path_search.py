exec(open('spine_probe.py').read().split('for root,name')[0])
from collections import defaultdict
roots=[0x52b00,0x5ae60,0x5c5a0,0x6aa00]
labels={
 'parent_effect':lambda a,b:checksum(a),
 'child_effect':lambda a,b:checksum(b),
 'parent_local':lambda a,b:local[a],
 'child_local':lambda a,b:local[b],
 'delta_effect':lambda a,b:checksum(a)^checksum(b),
 'local_xor_child_effect':lambda a,b:local[a]^checksum(b),
 'effect_xor_child_local':lambda a,b:checksum(a)^local[b],
 'delta_local':lambda a,b:local[a]^local[b],
}
patterns=[b'dog',b'god',b'FLAG{',b'}GALF',b'FLAG',b'{GALF',b'fortid{',b'{ditrof',b'hunter2']
for kind,calc in labels.items():
 print('KIND',kind)
 for pat in patterns:
  matches=[];prefix={}
  for a in syms:
   stack=[(a,0,[a])]
   while stack:
    cur,pos,path=stack.pop()
    if pos==len(pat):
     matches.append(path)
     if len(matches)>=5:break
     continue
    for c in calls[cur]:
     if calc(cur,c)==pat[pos]:stack.append((c,pos+1,path+[c]))
   if len(matches)>=5:break
  if matches: print(pat,'found',len(matches),[[hex(x) for x in m] for m in matches[:2]])
 print('prefix longest')
 for pat in (b'FLAG{',b'dog'):
  longest=0;example=[]
  for a in syms:
   if not calls[a]:continue
   st=[(a,0,[a])]
   while st:
    cur,pos,path=st.pop()
    if pos>longest:longest=pos;example=path
    if pos==len(pat):break
    for c in calls[cur]:
     if calc(cur,c)==pat[pos]:st.append((c,pos+1,path+[c]))
  print(' ',pat,'longest',longest,'ex',[hex(a) for a in example])
