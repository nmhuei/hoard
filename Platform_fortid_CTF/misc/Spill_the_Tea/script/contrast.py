import numpy as np, cv2, scipy.ndimage as nd
import solve_advanced as s
N=41
truth=np.full((N,N),-1,dtype=int)
qr=s.qr
for r,c in [(0,0),(0,34),(34,0)]:
 t=__import__('qrcode').QRCode(version=6,error_correction=2);t.modules_count=N;t.modules=[[None]*N for _ in range(N)];t.setup_position_probe_pattern(r,c)
 for rr in range(N):
  for cc in range(N):
   if t.modules[rr][cc] is not None: truth[rr,cc]=int(t.modules[rr][cc])
# timing rows/cols, and alignment other than overlapping finder (from qrcode)
q=__import__('qrcode').QRCode(version=6,error_correction=2);q.modules_count=N;q.modules=[[None]*N for _ in range(N)]
for r,c in ((0,0),(0,34),(34,0)):q.setup_position_probe_pattern(r,c)
q.setup_position_adjust_pattern();q.setup_timing_pattern()
for r in range(N):
 for c in range(N):
  if q.modules[r][c] is not None and truth[r,c]<0:truth[r,c]=int(q.modules[r][c])
regions={'all':truth>=0,'central':(truth>=0)&(np.indices((N,N))[0]>6)&(np.indices((N,N))[0]<34), 'left':(truth>=0)&(np.indices((N,N))[1]<8)&(np.indices((N,N))[0]>6)&(np.indices((N,N))[0]<34),'top':(truth>=0)&(np.indices((N,N))[0]<9)&(np.indices((N,N))[1]>8)&(np.indices((N,N))[1]<33)}
for key,x in [('mean',s.gray.mean(axis=2)),('median',s.q50),('q90',s.q90),('min',s.q10),('R',s.patch[:,:,:,-1].mean(axis=2)),('B',s.patch[:,:,:,0].mean(axis=2))]:
 for sigma in [.9,1.6,2.7,4.5,7]:
  smooth=nd.gaussian_filter(x,sigma)
  dat=x-smooth
  for bias in [-16,-8,-4,0,4,8,16]:
   pred=dat<bias
   rate=[(np.mean(pred[reg]==truth[reg]),np.sum(reg)) for reg in regions.values()]
   if rate[2][1]>10 and rate[2][0]>.7:
    print('good',key,sigma,bias,rate)
# Plain threshold for each known area for reference
for name,region in regions.items():
 vals=s.q50[region];labels=truth[region]
 print('region',name,'count',len(vals),'black mean',np.mean(vals[labels==1]),'white mean',np.mean(vals[labels==0]))
 for cut in [16,20,25,35,50,70,100,130,170]:
  pred=vals<cut
  print(cut,round(np.mean(pred==labels),3),end=' ; ')
 print()
