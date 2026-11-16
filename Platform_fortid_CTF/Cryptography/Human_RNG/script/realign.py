import os
os.environ['NUMBA_CACHE_DIR']=os.path.abspath('script/cache')
import numpy as np,qrcode,re
from numba import njit
from scipy.ndimage import gaussian_filter1d
known=np.load('script/known.npy').ravel();t=np.load('script/aligned_frames.npy');v=np.load('script/frame_feature.npy');coords=np.load('script/coords.npy');flat=coords[:,0]*41+coords[:,1]
from PIL import Image
ct=(np.array(Image.open('challenge/ciphertext.png').convert('L'))[::10,::10]<128).astype(int).ravel()
@njit
def dp(known,center,v,width=35,pen=.15):
 n=len(known);w=width*2+1;prev=np.zeros(w);trace=np.zeros((n,w),np.int16)
 for i in range(n):
  cur=np.full(w,-1e20)
  for k in range(w):
   j=center[i]+k-width
   if j<0 or j>=len(v):continue
   f=max(-2.,min(2.,v[j]-.08));gain=abs(f)*.4 if known[i]<0 else (2*known[i]-1)*f
   if i==0:cur[k]=gain-.02*(k-width)**2;continue
   for d in range(1,10):
    pk=j-d-center[i-1]+width
    if pk<0 or pk>=w:continue
    z=prev[pk]-pen*(d-2.9)**2+gain
    if z>cur[k]:cur[k]=z;trace[i,k]=pk
  prev=cur
 k=np.argmax(prev);score=prev[k];times=np.zeros(n,np.int32)
 for i in range(n-1,-1,-1):
  times[i]=center[i]+k-width;k=trace[i,k]
 return score,times

def candidate(prefix='',end='',b=0):
 body=(prefix+'a'*44)[:44]
 if end:body=body[:-len(end)]+end
 q=qrcode.QRCode(version=6,error_correction=2,mask_pattern=0,border=0);q.add_data('FortID{'+body+'}');q.make(fit=False)
 key=np.array(q.modules,dtype=int).ravel()^ct
 obs=known.copy()
 inds=np.array([i for k in list(range(b,60,4))+list(range(60+b,172,4)) for i in range(k*8,k*8+8)])
 obs[flat[inds]]=key[flat[inds]]
 return obs
if __name__=='__main__':
 center=np.rint(gaussian_filter1d(t.astype(float),8)).astype(np.int32)
 prefixes=['try_sa','tsp_sa','two_sa','typo_s','tram_s','trip_s','trp_ff','vrqjig','the_sa','stop_s','tap_sa','top_sa','too_sa','tip_sa','spy_sa','dry_sa','cry_sa','fry_sa','pro_sa']
 for p in prefixes:
  sc,ti=dp(candidate(prefix=p),center,v)
  print(p,round(sc,3),flush=True)
  np.save('script/realign_'+p+'.npy',v[ti])
