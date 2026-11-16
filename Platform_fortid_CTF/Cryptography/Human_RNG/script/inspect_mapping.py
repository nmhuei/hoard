import qrcode,numpy as np,re
from PIL import Image
from pathlib import Path
root=Path.cwd()
s=(root/'script/block_data.h').read_text()
H={}
for b in range(4):
 for name in ('MASKS','CTS','FS'):
  H[b,name]=np.array([float(x.strip().rstrip('f')) for x in re.search(r'B%d_%s\[344\] = \{(.*?)\}'%(b,name),s).group(1).split(',')])
q=qrcode.QRCode(version=6,error_correction=2,mask_pattern=0,border=0)
q.add_data('FortID{'+'a'*44+'}')
q.map_data=lambda *args:None
q.make(fit=False)
coords=[]; row=40;inc=-1
for col in range(40,0,-2):
 if col<=6:col-=1
 while True:
  for c in (col,col-1):
   if q.modules[row][c] is None:coords.append((row,c))
  row+=inc
  if row<0 or row>=41:
   row-=inc;inc=-inc;break
ct=(np.array(Image.open(root/'challenge/ciphertext.png').convert('L'))[::10,::10]<128).astype(int)
f=np.load(root/'script/aligned_f.npy')
print('coords',len(coords),f.shape)
for b in range(4):
 inds=[i for k in list(range(b,60,4))+list(range(60+b,172,4)) for i in range(k*8,k*8+8)]
 xy=np.array([coords[i] for i in inds]);m=(xy.sum(axis=1)%2==0).astype(int);c=ct[xy[:,0],xy[:,1]];v=f[xy[:,0]*41+xy[:,1]]
 print(b,'mask errs',sum(m!=H[b,'MASKS']),'ct errs',sum(c!=H[b,'CTS']),'f errs',np.max(abs(v-H[b,'FS'])))
 print('data observed',np.packbits((v>.08).astype(int)^c^m)[:15])
np.save(root/'script/coords.npy',np.array(coords))
