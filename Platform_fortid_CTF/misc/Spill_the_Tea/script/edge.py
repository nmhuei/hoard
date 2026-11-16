import numpy as np, cv2
P=np.load('grid_affine_refined.npy')
im=cv2.cvtColor(cv2.resize(cv2.imread('../challenge/flag.jpg'),(1152,2048)),cv2.COLOR_BGR2GRAY).astype('float32')
R,C=np.indices((41*16,41*16));r=(R+.5)/16;c=(C+.5)/16
x=(P[0]+c*P[2]+r*P[4])*2;y=(P[1]+c*P[3]+r*P[5])*2
w=cv2.remap(im,x.astype('float32'),y.astype('float32'),cv2.INTER_LINEAR)
for name,r0,r1,c0,c1 in [('TR',0,7,34,41),('BL',34,41,0,7),('TL',0,7,0,7),('center',13,29,13,29)]:
 crop=w[r0*16:r1*16,c0*16:c1*16]
 gx=np.abs(np.diff(crop,axis=1));gy=np.abs(np.diff(crop,axis=0))
 xx=[round(float(np.mean(gx[:,i::16])),1) for i in range(16)]
 yy=[round(float(np.mean(gy[i::16,:])),1) for i in range(16)]
 print(name,'x',xx,'y',yy)
