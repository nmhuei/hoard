import numpy as np, qrcode.util as util
from pathlib import Path
S=Path(__file__).resolve().parent
ns={'__file__':str(S/'decode.py')}
exec(compile((S/'decode.py').read_text().split('for mode in range(4):')[0],str(S/'decode.py'),'exec'),ns)
for k in ['coords','rr','cc','q10','q50','q90','std','whitefrac','neutralfrac','N']:globals()[k]=ns[k]
w=(q50>135)&(q90>190)
b=(q90<80)&(std<20)&(neutralfrac>.8)
for mask in range(8):
 f=util.mask_func(mask)
 bs=[]
 for k,(r,c) in enumerate(coords):
  letter='1' if b[r,c] else ('0' if w[r,c] else '?')
  if letter!='?' and f(r,c):letter='1' if letter=='0' else '0'
  bs.append(letter)
 print('MASK',mask,'known',sum(x!='?' for x in bs))
 for j in range(40):
  group=bs[j*8:j*8+8]
  print('%02d'%j,''.join(group),end=' | ')
  if j%4==3:print()
for idx in range(24):
 r,c=coords[idx]
 print('BIT',idx,r,c,'q50',int(q50[r,c]),'q90',int(q90[r,c]),'std',round(float(std[r,c])),'white',round(float(whitefrac[r,c]),2),'neutral',round(float(neutralfrac[r,c]),2))
print('TRANSPOSED')
for mask in range(8):
 f=util.mask_func(mask)
 bs=[]
 for r,c in coords:
  letter='1' if b[c,r] else ('0' if w[c,r] else '?')
  if letter!='?' and f(r,c):letter='1' if letter=='0' else '0'
  bs.append(letter)
 print(mask,' '.join(''.join(bs[i*8:i*8+8]) for i in range(16)))
import qrcode
Q=qrcode.QRCode(version=6,error_correction=qrcode.constants.ERROR_CORRECT_H,box_size=1,border=0,mask_pattern=0)
Q.add_data('FLAG{example_test_value}');Q.make(fit=False)
a=np.array(Q.modules,dtype=np.uint8)
synthetic=''.join(str(int(a[r,c])^int(util.mask_func(0)(r,c))) for r,c in coords)
print('SYNTHETIC',synthetic[:80],hex(int(synthetic[:8],2)))
