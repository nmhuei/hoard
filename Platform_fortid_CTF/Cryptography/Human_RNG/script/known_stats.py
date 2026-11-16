exec(open('script/inspect_mapping.py').read().split("print('coords'")[0])
qr=qrcode.QRCode(version=6,error_correction=2,mask_pattern=0,border=0);qr.add_data('FortID{'+'a'*44+'}');qr.make(fit=False)
a=np.array(qr.modules,dtype=int);know=np.array([[x is not None for x in row] for row in q.modules]);
for b in range(4):
 for j in range(15):
  for bit in range(8):
   pos=(b*15+j)*8+bit-12
   # known prefix/suffix or ASCII top bits
   if pos<7*8 or pos>=51*8 or pos%8<2:
    r,c=coords[(4*j+b)*8+bit];know[r,c]=True
k=a^ct;f=f.reshape(41,41)
for axis in [0,1]:
 for st in range(0,41,5):
  mask=know.copy()
  if axis==0:mask[:st]=False;mask[st+5:]=False
  else:mask[:,:st]=False;mask[:,st+5:]=False
  print('axis',axis,st,'known',sum(mask.flat),'errs',sum(((k!=(f>.08))&mask).flat))
np.save(root/'script/known.npy',np.where(know,k,-1))
