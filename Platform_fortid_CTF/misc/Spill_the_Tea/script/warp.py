import numpy as np,cv2
from scipy.interpolate import RBFInterpolator
from scipy.ndimage import map_coordinates
import solve_advanced as s
rawx=np.array([[3,3,3,2,-1],[1,3,4,4,5],[1,3,5,6,8],[-1,5,6,8,12],[-1,3,7,11,16]],float)
rawy=np.array([[-7,-5,-4,-2,-2],[-9,-8,-6,-6,-6],[-9,-8,-8,-7,-7],[-7,-6,-6,-6,-6],[-4,-2,-3,-5,-4]],float)
nodes=np.array([(r,c) for r in [4,12,20,28,36] for c in [4,12,20,28,36]])
rr,cc=np.indices((41,41))
points=np.column_stack((rr.ravel(),cc.ravel()))
from scipy.interpolate import RBFInterpolator
def interp(values):
 f=RBFInterpolator(nodes,values.ravel()+.5,kernel='thin_plate_spline',smoothing=8)
 return f(points).reshape(41,41)
X=interp(rawx);Y=interp(rawy)
np.save(s.S/'warp_dx.npy',X)
np.save(s.S/'warp_dy.npy',Y)
print('warp x and y samples',[(int(r),int(c),round(X[r,c],1),round(Y[r,c],1)) for r,c in [(0,0),(0,40),(20,20),(40,0),(40,40)]])
# original image P defines pixel coord in downscaled (576 x 1024) space
p=s.P
im=cv2.resize(cv2.imread(str(s.S.parent/'challenge/flag.jpg')),(1152,2048))
off=np.linspace(-.18,.18,5)
samples=[]
for dy in off:
 for dx in off:
  x=(p[0]+(cc+.5+dx+X/16)*p[2]+(rr+.5+dy+Y/16)*p[4])*2
  y=(p[1]+(cc+.5+dx+X/16)*p[3]+(rr+.5+dy+Y/16)*p[5])*2
  samples.append(cv2.remap(im,x.astype('float32'),y.astype('float32'),cv2.INTER_LINEAR))
samples=np.stack(samples,axis=2).astype(float)
lum=samples.mean(axis=3)
med=np.median(lum,axis=2);low=np.quantile(lum,.1,axis=2);hi=np.quantile(lum,.9,axis=2)
np.save(s.S/'warp_gray.npy',med)
# known qrcode patterns evaluate accuracy
import qrcode
q=qrcode.QRCode(version=6,error_correction=2);q.modules_count=41;q.modules=[[None]*41 for _ in range(41)]
for r,c in ((0,0),(0,34),(34,0)):q.setup_position_probe_pattern(r,c)
q.setup_position_adjust_pattern();q.setup_timing_pattern()
known=np.array([[v is not None for v in row] for row in q.modules])
actual=np.array([[v is True for v in row] for row in q.modules])
regions={'all':known,'TL':known&(rr<8)&(cc<8),'TR':known&(rr<8)&(cc>32),'BL':known&(rr>32)&(cc<8),'timing':known&(rr>=8)&(rr<33)&(cc==6)}
for name,k in regions.items():
 print('known',name,'count',sum(k.ravel()),'old_accuracy',round(float(np.mean((s.q50[k]<90)==actual[k])),3),'new_accuracy',round(float(np.mean((med[k]<90)==actual[k])),3),'newbest:',[(t,round(float(np.mean((med[k]<t)==actual[k])),3)) for t in [18,25,35,50,100,160]])
# inspect center gray
for r in range(15,26):print('%02d '%r+' '.join('%02d'%int(v) for v in med[r,15:26]))
