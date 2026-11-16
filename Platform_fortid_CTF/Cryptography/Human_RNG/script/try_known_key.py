import numpy as np,reedsolo
from PIL import Image
coords=np.load('script/coords.npy');ct=(np.array(Image.open('challenge/ciphertext.png').convert('L'))[::10,::10]<128).astype(int)
k=np.array(list(map(int,open('challenge/bitstream.txt').read().split('<')[0])))
rs=reedsolo.RSCodec(28)
for off in range(len(k)-1681+1):
 m=ct^k[off:off+1681].reshape(41,41);bits=[m[r,c]^int((r+c)%2==0) for r,c in coords[:1376]];cw=np.packbits(bits)
 try:
  data=b''.join(bytes(rs.decode(bytes(cw[b:60:4])+bytes(cw[60+b::4]))[0]) for b in range(4))
  print('FOUND',off,data)
 except reedsolo.ReedSolomonError:pass
print('Known-keystream offset scan finished.')
