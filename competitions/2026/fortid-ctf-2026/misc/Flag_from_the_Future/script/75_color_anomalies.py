from PIL import Image
import numpy as np
a=np.asarray(Image.open('../challenge/screenshot.png'))[:,:,0]
for v in (1,203):
 y,x=np.where(a==v)
 print(v,'count',len(x))
 print('first30',list(zip(x[:30],y[:30])))
 print('x_mod8',np.bincount(x%8,minlength=8),'y_mod8',np.bincount(y%8,minlength=8))
