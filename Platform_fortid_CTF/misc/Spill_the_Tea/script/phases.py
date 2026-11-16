import numpy as np,cv2
from scipy.ndimage import gaussian_filter1d
import edge
w=edge.w
gx=np.abs(np.diff(w,axis=1))
gy=np.abs(np.diff(w,axis=0))
for typ,g in [('x',gx),('y',gy)]:
 print('---',typ)
 for r in [4,12,20,28,36]:
  row=[]
  for c in [4,12,20,28,36]:
   a=max(0,(r-4)*16);b=min(41*16,(r+4)*16)
   u=max(0,(c-4)*16);v=min(41*16,(c+4)*16)
   crop=g[a:b,u:v]
   p=np.array([np.mean(crop[:,k::16]) if typ=='x' else np.mean(crop[k::16,:]) for k in range(16)])
   smooth=gaussian_filter1d(p,1,mode='wrap')
   k=int(np.argmax(smooth));score=round(float((smooth[k]-np.median(smooth))/(np.std(smooth)+.001)),2)
   row.append(f'{k:02d}({score:.1f})')
  print('r',r,':',' '.join(row))
