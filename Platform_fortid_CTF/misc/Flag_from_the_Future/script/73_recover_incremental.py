import numpy as np, string, sys
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import convolve
im=np.asarray(Image.open('../challenge/screenshot.png').convert('L'))
obs=np.asarray([[im[y+3,x+9]>127 for x in range(0,3056,8)] for y in range(0,288,8)],dtype=np.uint8)
k=np.ones((3,3),dtype=np.uint8);k[1,1]=0
font=ImageFont.truetype('/home/light/Downloads/claude-scratch/flagfuture/dejavu-fonts-ttf-2.37/ttf/DejaVuSansMono-Bold.ttf',16)
CHARS=string.ascii_letters+string.digits+'_-.!?@#$%&*+=/:; ,}'
def forward(s):
    cv=Image.new('L',(520,116))
    ImageDraw.Draw(cv).text((48,44),s,font=font,fill=255,anchor='lt')
    a=(np.asarray(cv)>=128).astype(np.uint8)
    for i in range(18):
        nn=convolve(a,k,mode='constant')
        a=((nn==3)|((nn==2)&(a==1))).astype(np.uint8)
    return a[32:68,41:423]
def safe_end(n):
    return max(0,min(382,int(7+font.getlength('X'*n))-18-1))
def chk(s):
    a=forward(s); end=safe_end(len(s))
    return int((a[:,:end]!=obs[:,:end]).sum()),end, np.flatnonzero((a!=obs).any(axis=0))[:12]
prefix=sys.argv[1] if len(sys.argv)>1 else 'FortID{'
print('prefix',prefix,'safe',safe_end(len(prefix)),'matches',chk(prefix)[:2],flush=True)
res=[]
for c in CHARS:
    s=prefix+c
    mis,end,_=chk(s)
    res.append((mis,c))
res.sort()
print('candidates',res,'safe',safe_end(len(prefix)+1),flush=True)
for score,c in res[:5]:
    g=forward(prefix+c)
    cs=np.flatnonzero((g!=obs).any(0))
    print(c,'global differs xfirst=',cs[:10], 'mismatches',int((g!=obs).sum()),flush=True)
