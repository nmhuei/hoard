import cv2, numpy as np, qrcode,qrcode.util as util,qrcode.base
from pathlib import Path
S=Path(__file__).resolve().parent
P=np.load(S/'grid_affine_refined.npy')
im=cv2.resize(cv2.imread(str(S.parent/'challenge/flag.jpg')),(1152,2048))
N=41
R,C=np.indices((N,N))
off=np.linspace(-.22,.22,5)
patch=[]
for dy in off:
 for dx in off:
  x=(P[0]+(C+.5+dx)*P[2]+(R+.5+dy)*P[4])*2
  y=(P[1]+(C+.5+dx)*P[3]+(R+.5+dy)*P[5])*2
  patch.append(cv2.remap(im,x.astype('float32'),y.astype('float32'),cv2.INTER_LINEAR))
patch=np.stack(patch,axis=2).astype(float)
gray=patch.mean(axis=-1)
q10=np.quantile(gray,.1,axis=2);q50=np.median(gray,axis=2);q90=np.quantile(gray,.9,axis=2)
std=np.std(gray,axis=2)
color=np.ptp(patch,axis=3)
neutral=(color<8).mean(axis=2)
white=(gray>170).mean(axis=2)
dark=(gray<60).mean(axis=2)
qr=qrcode.QRCode(version=6,error_correction=2)
qr.modules_count=N;qr.modules=[[None]*N for _ in range(N)]
for r,c in ((0,0),(0,34),(34,0)):qr.setup_position_probe_pattern(r,c)
qr.setup_position_adjust_pattern();qr.setup_timing_pattern();qr.setup_type_info(False,0)
avail=np.array([[v is None for v in row] for row in qr.modules])
coords=[];inc=-1;row=N-1
for col0 in range(N-1,0,-2):
 col=col0-1 if col0<=6 else col0
 while True:
  for col1 in (col,col-1):
   if avail[row,col1]:coords.append((row,col1))
  row+=inc
  if row<0 or row>=N:
   row-=inc;inc=-inc;break
coords=coords[:1376]
rr=np.array([r for r,c in coords]);cc=np.array([c for r,c in coords])
def data(payload,ecc):
 return np.unpackbits(np.array(util.create_data(6,ecc,[util.QRData(payload,mode=util.MODE_8BIT_BYTE)]),dtype=np.uint8))
def summary():
 for a,b in [(175,50),(185,40),(200,40),(210,35)]:
  B=(q10>a)&(white>.45)
  D=(q90<b)&(std<16)&(neutral>.85)
  print('threshold',a,b,'white',B[rr,cc].sum(),'black',D[rr,cc].sum(),'overlap',(B&D)[rr,cc].sum())
 if 1:
  for ecc in (1,0,3,2):
   best=[]
   for length in range(5,54):
    try: dat=data(b'A'*length,ecc)
    except Exception:break
    for mask in range(8):
     masked=dat^np.array([util.mask_func(mask)(int(r),int(c)) for r,c in coords],dtype=np.uint8)
     # input-known-data bits (byte codeword bit positions below 60...varies among ecc)
     nb=sum(b.data_count for b in qrcode.base.rs_blocks(6,ecc))
     # QR bit stream byte order interleaves data for first nb positions
     # known first 12 bits header, and rest after character content
     known_idx=[]
     for i in range(nb*8):
      # mapped codeword order: data byte index i//8 -> the original data sequence index
      blocks=qrcode.base.rs_blocks(6,ecc);dc=[x.data_count for x in blocks];n=len(blocks);seq=[(j,k) for k in range(max(dc)) for j in range(n) if k<dc[j]]
      j,k=seq[i//8];index=sum(dc[:j])+k;logical=index*8+i%8
      if logical<12 or logical>=12+length*8:known_idx.append(i)
     inds=np.array(known_idx,int)
     # known white in photo, expect zeros, known dark expect ones
     obs_w=((q10>175)&(white>.55))[rr,cc]
     obs_b=((q90<40)&(std<15)&(neutral>.85))[rr,cc]
     widx=inds[obs_w[inds]];bidx=inds[obs_b[inds]]
     hit=(masked[widx]==0).sum()+(masked[bidx]==1).sum()
     evidence=len(widx)+len(bidx)
     if evidence>20:best.append((round(hit/evidence,3),hit,evidence,length,mask))
   print('ecc',ecc,'top',sorted(best,reverse=True)[:12])
if __name__=='__main__':summary()
