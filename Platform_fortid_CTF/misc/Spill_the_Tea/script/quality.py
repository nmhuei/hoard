import solve_advanced as s,numpy as np,qrcode.util as u,qrcode.base as base
v=np.load('warp_gray.npy')
ecc=3;mask=3
data=bytes(b'FortID{' + b'A'*63)
expected=s.data(data,ecc)^np.array([u.mask_func(mask)(int(r),int(c)) for r,c in s.coords],np.uint8)
blocks=base.rs_blocks(6,ecc);dc=[x.data_count for x in blocks];seq=[(j,k) for k in range(max(dc)) for j in range(len(dc)) if k<dc[j]]
buf=u.BitBuffer();buf.put(4,4);buf.put(70,8)
for a in b'FortID{':buf.put(a,8)
positions=[]
for i in range(len(buf)):
 logicalbyte=i//8;bit=i%8
 ii=next(j for j,(bl,k) in enumerate(seq) if sum(dc[:bl])+k==logicalbyte)
 positions.append((ii*8+bit,buf.get(i)))
rows=[]
for idx,truth in positions:
 r,c=s.coords[idx];m=u.mask_func(mask)(int(r),int(c));actual=int(v[r,c]<45)^int(m)
 rows.append((idx,r,c,float(v[r,c]),int(actual==truth),int(truth)))
print('total correct',sum(t[4] for t in rows),'/',len(rows))
for cutlo,cuthi in [(0,12),(12,20),(20,28),(28,36),(36,50),(50,80),(80,150),(150,255)]:
 a=[t for t in rows if cutlo<=t[3]<cuthi]
 print('bin',cutlo,cuthi,'n',len(a),'acc',round(sum(t[4] for t in a)/max(1,len(a)),3),'expected ones',sum(t[5] for t in a))
print('errors')
for idx,r,c,g,ok,t in rows:
 if not ok:print(idx,r,c,round(g),t)
