import numpy as np,cv2
from scipy.optimize import minimize
from pathlib import Path
S=Path(__file__).resolve().parent
im=cv2.imread(str(S.parent/'challenge/flag.jpg'))
im=cv2.resize(im,(1152,2048))
gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(float)
initial=np.load(S/'grid_affine.npy')
# Treat finder patterns in TR/BL independently.
r0,c0=np.indices((7,7))
expected=(r0==0)|(r0==6)|(c0==0)|(c0==6)|((r0>=2)&(r0<=4)&(c0>=2)&(c0<=4))
def samples(P,dy,dx):
 rr=np.concatenate([r0.ravel(),(r0+34).ravel()])
 cc=np.concatenate([(c0+34).ravel(),c0.ravel()])
 x=(P[0]+(cc+.5+dx)*P[2]+(rr+.5+dy)*P[4])*2
 y=(P[1]+(cc+.5+dx)*P[3]+(rr+.5+dy)*P[5])*2
 return cv2.remap(gray,x.astype('float32').reshape(-1,1),y.astype('float32').reshape(-1,1),cv2.INTER_LINEAR).ravel()
def metric(P,verbose=False):
 vals=np.stack([samples(P,y,x) for y in (-.15,0,.15) for x in (-.15,0,.15)])
 hi=np.quantile(vals,.9,axis=0).reshape(2,7,7)
 lo=np.quantile(vals,.1,axis=0).reshape(2,7,7)
 center=vals[4].reshape(2,7,7)
 # Clean upper-right is primary anchor; for BL tea can cover white pattern
 expectedblack=np.broadcast_to(expected,(2,7,7))
 blackpen=np.square(np.maximum(hi-60,0)/150)
 whitepen=np.square(np.maximum(155-lo,0)/155)
 bw=np.where(expectedblack,blackpen,whitepen)
 score=np.mean(bw[0])*1.5+np.mean(bw[1])*.7
 delta=P-initial
 reg=.001*(np.sum(delta[:2]**2)+35*np.sum(delta[2:]**2))
 if verbose:
  for k in range(2):
   print(['TR','BL'][k],'strong black mistakes',np.count_nonzero((hi[k]>120)&expected),'strong white mistakes',np.count_nonzero((lo[k]<100)&~expected),'center accuracy',np.mean((center[k]<120)==expected))
 return score+reg
print('initial',initial,metric(initial,True),flush=True)
for dy in [0,3,6,9]:
 for ddy in [-.55,-.35,-.2,0,.2]:
  X=initial.copy();X[1]+=dy;X[5]+=ddy
  print('try',dy,ddy,round(metric(X),4))
for init in [initial, initial+np.array([0,6,0,0,0,-.38]),initial+np.array([0,3,0,0,0,-.25])]:
 opt=minimize(metric,init,method='Powell',options={'maxiter':300,'xtol':1e-4,'ftol':1e-6})
 print('solved',opt.x,'score',opt.fun,'diagnostic',metric(opt.x,True),flush=True)
 if opt.fun<metric(initial):
  np.save(S/'grid_affine_refined.npy',opt.x)
