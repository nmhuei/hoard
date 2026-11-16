import sys
sys.path.insert(0,'script')
from probe_scores import score
import numpy as np,qrcode
from PIL import Image
ct=(np.array(Image.open('challenge/ciphertext.png').convert('L'))[::10,::10]<128).ravel().astype(int)
coords=np.load('script/coords.npy');idx=coords[:,0]*41+coords[:,1];known=np.load('script/known.npy').ravel();pairs={}
for b in range(4):
 inds=[i for k in list(range(b,60,4))+list(range(60+b,172,4)) for i in range(k*8,k*8+8)]
 lookup={p:i for i,p in enumerate(idx[inds])};arr=[]
 for p in range(1680):
  if p in lookup and p+1 in lookup:arr.append((lookup[p],lookup[p+1]))
  elif p in lookup and known[p+1]>=0:arr.append((lookup[p],344+known[p+1]))
  elif p+1 in lookup and known[p]>=0:arr.append((lookup[p+1],344+known[p]))
 pairs[b]=arr
 print('b',b,'pairs',len(arr))
np.save('script/b0_pairs.npy',np.array(pairs[0],dtype=int))
for p in ['try_sa','tsp_sa','two_sa','typo_s','tram_s','trip_s','trp_ff','vrqjig','the_sa','stop_s','tap_sa','top_sa','too_sa','tip_sa','spy_sa','dry_sa','cry_sa','fry_sa','pro_sa']:
 body=p+'a'*(44-len(p));q=qrcode.QRCode(version=6,error_correction=2,mask_pattern=0,border=0);q.add_data('FortID{'+body+'}');q.make(fit=False)
 key=np.array(q.modules).ravel().astype(int)^ct
 inds=[i for k in list(range(0,60,4))+list(range(60,172,4)) for i in range(k*8,k*8+8)]
 k=np.r_[key[idx[inds]],0,1];pa=np.array(pairs[0]);print(p,'trans',sum(k[pa[:,0]]!=k[pa[:,1]]),score(body)[0])
