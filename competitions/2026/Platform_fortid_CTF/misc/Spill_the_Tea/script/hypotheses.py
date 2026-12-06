import numpy as np, qrcode, qrcode.base, qrcode.util as util
from pathlib import Path
S=Path(__file__).resolve().parent
ns={'__file__':str(S/'decode.py')}
exec(compile((S/'decode.py').read_text().split('for mode in range(4):')[0],str(S/'decode.py'),'exec'),ns)
for k in ['coords','rr','cc','q10','q50','q90','std','whitefrac','neutralfrac','N']:globals()[k]=ns[k]
from itertools import product
def payload(code, length, fill):
 flag=b'FLAG{'+bytes([fill])*(length-6)+b'}'
 return np.unpackbits(np.array(util.create_data(6,code,[util.QRData(flag,mode=util.MODE_8BIT_BYTE)]),dtype=np.uint8))
qs=q50[rr,cc]; qs90=q90[rr,cc]; v=std[rr,cc]
white=(qs>170)&(qs90>195)
black=(qs>19)&(qs<34)&(qs90<45)&(v<8)
print('confident white',white.sum(),'black',black.sum())
scorelist=[]
for ecc in [1,0,3,2]:
 ndata=sum(b.data_count for b in qrcode.base.rs_blocks(6,ecc))
 for length in range(10,min(58,ndata-2)):
  a=payload(ecc,length,ord('a'))
  z=payload(ecc,length,ord('z'))
  invariant=np.repeat(np.all(a.reshape(-1,8)==z.reshape(-1,8),axis=1),8)&(np.arange(len(a))<ndata*8)
  for mask in range(8):
   mf=util.mask_func(mask)
   m=np.array([mf(int(r),int(c)) for r,c in coords],dtype=np.uint8)
   pred=a^m
   for flip in [False,True]:
    if flip:
     W=(q50[cc,rr]>170)&(q90[cc,rr]>195)
     B=(q50[cc,rr]>19)&(q50[cc,rr]<34)&(q90[cc,rr]<45)&(std[cc,rr]<8)
    else: W=white; B=black
    wobs=W&invariant; bobs=B&invariant
    nw=int(wobs.sum()); nb=int(bobs.sum())
    bw=int((wobs&(pred==1)).sum())
    bb=int((bobs&(pred==0)).sum())
    if nw+nb>12:scorelist.append(((3*bw+bb)/(3*nw+nb),ecc,length,mask,flip,nw,nb,bw,bb))
print('BEST HYPOTHESES')
for item in sorted(scorelist)[:50]:print(*item)
