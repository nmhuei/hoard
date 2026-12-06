import cv2,numpy as np,qrcode,qrcode.base,qrcode.util as util,reedsolo
from pathlib import Path
from collections import Counter
BASE=Path(__file__).resolve().parent.parent
N=41
im=cv2.imread(str(BASE/'challenge/flag.jpg'))
im=cv2.resize(im,(1152,2048))
P=np.load(BASE/'script/grid_affine_refined.npy')
R,C=np.indices((N,N))
offs=np.linspace(-.16,.16,7)
patch=[]
for dy in offs:
 for dx in offs:
    x=(P[0]+(C+.5+dx)*P[2]+(R+.5+dy)*P[4])*2
    y=(P[1]+(C+.5+dx)*P[3]+(R+.5+dy)*P[5])*2
    samp=cv2.remap(im,x.astype('float32'),y.astype('float32'),cv2.INTER_LINEAR)
    patch.append(samp)
patch=np.stack(patch,axis=2).astype(float)
gray=patch.mean(axis=-1)
q10=np.quantile(gray,.1,axis=-1)
q50=np.quantile(gray,.5,axis=-1)
q90=np.quantile(gray,.9,axis=-1)
std=np.std(gray,axis=-1)
whitefrac=(gray>135).mean(axis=-1)
neutralfrac=(np.ptp(patch,axis=-1)<8).mean(axis=-1)
print('FEATURES in finder:')
def stats(name,rr,cc,target):
 sub=np.zeros((N,N),bool);sub[rr:rr+7,cc:cc+7]=True
 yy,xx=np.indices((7,7))
 targetarr= (yy==0)|(yy==6)|(xx==0)|(xx==6)|((yy>=2)&(yy<=4)&(xx>=2)&(xx<=4))
 s=sub.copy(); s[rr:rr+7,cc:cc+7]=targetarr==target
 for k,v in [('q10',q10),('q50',q50),('q90',q90),('std',std),('white%',whitefrac),('neutral%',neutralfrac)]:
  a=v[s];print(k,tuple(np.round(np.quantile(a,[0,.1,.5,.9,1]),1)),end=' | ')
 print()
for t in [True,False]:
 for nam,row,col in [('TR',0,34),('BL',34,0),('TL',0,0)]:
  print(nam,'black' if t else 'white',end=': ');stats(nam,row,col,t)
# QR template and bit traversal
qr=qrcode.QRCode(version=6,error_correction=2)
qr.modules_count=N;qr.modules=[[None]*N for _ in range(N)]
for r,c in [(0,0),(0,N-7),(N-7,0)]: qr.setup_position_probe_pattern(r,c)
qr.setup_position_adjust_pattern()
qr.setup_timing_pattern()
qr.setup_type_info(True,0)
avail=np.array([[v is None for v in row] for row in qr.modules])
coords=[]
inc=-1;row=N-1
for col0 in range(N-1,0,-2):
 col=col0-1 if col0<=6 else col0
 while True:
  for c in [col,col-1]:
   if avail[row,c]:coords.append((row,c))
  row+=inc
  if row<0 or row>=N:
   row-=inc;inc=-inc;break
print('data positions:',len(coords),'expected 172*8 + remainder 7=',172*8+7)
coords=coords[:172*8]
xy=np.array(coords)
rr,cc=xy[:,0],xy[:,1]
for mode in range(4):
 for w in [100,120,140,160,180]:
  for b in [35,50,65,80,100]:
   # white if any pixels bright; black if most neutral dark and smooth
   bright=(q90>w)&(whitefrac>.04)
   dark=(q90<b)&(std<(9+mode*7)) & (neutralfrac>(.7-mode*.15))
   known=bright|dark
   if mode==3:
    dark=(q50<b)&(std<35)
    known=bright|dark
   observations=dark
   rawbit=observations[rr,cc].astype(np.uint8)
   knownbit=known[rr,cc]
   unknown_bytes=np.any(~knownbit.reshape(172,8),axis=1)
   # (unmask xor) mask function, byte values
   results=[]
   for ecc in [2,3,0,1]:
    blocks=qrcode.base.rs_blocks(6,ecc)
    n=len(blocks)
    datas=[b.data_count for b in blocks]; ecs=[b.total_count-b.data_count for b in blocks]
    # interleaved mapping positions
    seq=[]
    for k in range(max(datas)):
     for j in range(n):
      if k<datas[j]:seq.append((j,k))
    for k in range(max(ecs)):
     for j in range(n):
      if k<ecs[j]:seq.append((j,datas[j]+k))
    for mask in range(8):
     maskfunc=util.mask_func(mask)
     bit=rawbit.copy()^np.array([maskfunc(int(r),int(c)) for r,c in coords],dtype=np.uint8)
     byte=np.packbits(bit.reshape(172,8),axis=1).ravel().tolist()
     bufs=[[0]*b.total_count for b in blocks]
     erased=[[] for _ in blocks]
     for k,(j,index) in enumerate(seq):
      bufs[j][index]=byte[k]
      if unknown_bytes[k]:erased[j].append(index)
     success=0; repaired=[]
     for j,b in enumerate(blocks):
      if len(erased[j])>ecs[j]:
       repaired.append(None);continue
      try:
       msg,ec,err=reedsolo.rs_correct_msg(bytearray(bufs[j]),ecs[j],erase_pos=erased[j])
       success+=1;repaired.append(bytes(msg))
      except reedsolo.ReedSolomonError: repaired.append(None)
     if success: results.append((success,ecc,mask,[len(x) for x in erased], [v[:22] if v else None for v in repaired]))
   if results:
    results.sort(reverse=True)
    print('SUCCESS',mode,w,b,'known_bits',round(knownbit.mean(),2),'erased_bytes',unknown_bytes.sum(),'results',results[:5])
    if results[0][0]==len(qrcode.base.rs_blocks(6,results[0][1])):
     print('FULLY DECODED');exit()
  print('sweep',mode,w,'complete')
