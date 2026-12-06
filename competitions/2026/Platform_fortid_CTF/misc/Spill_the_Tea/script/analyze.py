import cv2, numpy as np, qrcode, qrcode.util as util, scipy.optimize as opt
from scipy.ndimage import map_coordinates, gaussian_filter
from qrcode.constants import ERROR_CORRECT_H
from pathlib import Path

BASE=Path(__file__).resolve().parent.parent
im=cv2.imread(str(BASE/'challenge/flag.jpg'))
im=cv2.resize(im,(576,1024))
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(float)
g=gaussian_filter(g,0.9)
N=41
qr=qrcode.QRCode(version=6,error_correction=ERROR_CORRECT_H)
qr.modules_count=N;qr.modules=[[None]*N for _ in range(N)]
for r,c in ((0,0),(0,N-7),(N-7,0)):qr.setup_position_probe_pattern(r,c)
qr.setup_position_adjust_pattern()
qr.setup_timing_pattern()
# no version bits at v6
known=np.array([[v is not None for v in row] for row in qr.modules])
bits=np.array([[v is True for v in row] for row in qr.modules])
# restrict to three finder pattern squares for reliable fitting
rows,cols=np.where(known & (((np.indices((N,N))[0]<8)&(np.indices((N,N))[1]<8))|
    ((np.indices((N,N))[0]<8)&(np.indices((N,N))[1]>=N-8))|
    ((np.indices((N,N))[0]>=N-8)&(np.indices((N,N))[1]<8))))
expected=bits[rows,cols].astype(float)
# corner parameter represents top-left corner of whole QR, upper right and bottom left; project via affine
# fit 6 dims (tx,ty, x-axis step dx,dy and y-axis step dx,dy)
init=np.array([48.,190.,11.65,0.,0.03,11.65])
def get_xy(P,rs,cs):
    x=P[0]+(cs+.5)*P[2]+(rs+.5)*P[4]
    y=P[1]+(cs+.5)*P[3]+(rs+.5)*P[5]
    return x,y
def observed(P,rs=rows,cs=cols):
    x,y=get_xy(P,rs,cs)
    return map_coordinates(g, [y,x],order=1,mode='nearest')
def loss(P):
    obs=observed(P)
    e=np.where(expected>0.5, np.maximum(obs-55,0), np.maximum(205-obs,0))
    # cap large residuals when tea obscures a real white square
    e=np.minimum(e,110)
    off=(P-init)
    return np.mean(e*e)+0.4*(off[[0,1]]@off[[0,1]])+3*(off[[2,3,4,5]]@off[[2,3,4,5]])
r=opt.minimize(loss,init,method='Powell',options={'maxiter':400,'xtol':1e-5,'ftol':1e-6})
P=r.x
print('optimized:',P, 'loss:',r.fun,'initial:',loss(init))
print('3 finder accuracy with high confidence',sum((observed(P)>140)==(~(expected>0.5))),len(rows))
np.save(BASE/'script/grid_affine.npy',P)
rr,cc=np.indices((N,N)); xy=get_xy(P,rr,cc)
sample=map_coordinates(g,[xy[1].ravel(),xy[0].ravel()],order=1).reshape(N,N)
np.save(BASE/'script/grid_gray.npy',sample)
print('threshold: bin grid')
for i in list(range(0,10))+list(range(31,41)):
    print(f'{i:02}', ''.join('#' if x<120 else '.' for x in sample[i]))
# format bits check both placements by ECC/mask
qrs=np.array([[None for _ in range(N)] for _ in range(N)],dtype=object)
for ecc in [1,0,3,2]:
 for m in range(8):
    q=qrcode.QRCode(version=6,error_correction=ecc)
    q.modules_count=N;q.modules=[[None]*N for _ in range(N)]
    q.setup_type_info(False,m)
    match=wrong=0
    for row in range(N):
     for col in range(N):
      if q.modules[row][col] is not None and (row==8 or col==8):
       v=sample[row,col];weight=max(0.,min(1.,(abs(v-125)-15)/55))
       if (v<125)==q.modules[row][col]:match+=weight
       else:wrong+=weight
    print('FORMAT',ecc,m,'score',round(match-wrong,1),'match',round(match,1),'wrong',round(wrong,1))
