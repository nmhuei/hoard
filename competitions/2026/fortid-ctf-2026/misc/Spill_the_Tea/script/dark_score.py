import numpy as np
from scipy.ndimage import distance_transform_edt,gaussian_filter
import warp as w
k=w.known;truth=w.actual
v=w.med
pix=w.samples
rgb=np.median(pix,axis=2)
chroma=np.max(rgb,axis=-1)-np.min(rgb,axis=-1)
rb=rgb[:,:,2]-rgb[:,:,0]
std=np.std(w.lum,axis=2)
white=(v>150)
dist=distance_transform_edt(~white)
for vv in [25,35,45,55]:
 for dd in [.95,1.5,2.3,3.3,7,20]:
  for chrom in [8,15,30,255]:
   sel=(v<vv)&(dist<dd)&(chroma<chrom)&k
   total=int(sel.sum());correct=int((truth[sel]==1).sum())
   if total>=10 and correct/total>.88:
    print('threshold',vv,dd,chrom,'train-precision',round(correct/total,3),'n',total,'all-data-count',int(((v<vv)&(dist<dd)&(chroma<chrom))[w.s.rr,w.s.cc].sum()))
print('known white samples accuracy', np.mean(truth[k&white]==0),'n',int((k&white).sum()))
for name,sel in [('true black',k&truth),('false dark',k&~truth&(v<50))]:
 print(name,'count',int(sel.sum()))
 for f,feat in [('gray',v),('rb',rb),('chroma',chroma),('dist',dist),('std',std)]:
  x=feat[sel]
  print(f,np.round(np.quantile(x,[0,.1,.25,.5,.75,.9,1]),2).tolist())
