import dark_score as d,numpy as np
for std in [3,5,7,10,15,20,30]:
 for ch in [3,5,7,9,12]:
  sel=(d.v<45)&(d.chroma<ch)&(d.std<std)&(d.dist<3.5)
  train=sel&d.k
  tot=int(train.sum());correct=int((d.truth[train]==1).sum())
  if tot>=20:print('std',std,'chroma',ch,'true',correct,'false',tot-correct,'precision',round(correct/tot,3),'dataCount',int(sel[d.w.s.rr,d.w.s.cc].sum()))
