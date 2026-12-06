exec(open('73_recover_incremental.py').read().split('prefix=sys.argv')[0])
import random
ABC=string.ascii_letters+string.digits+'_-}'
W,H=256,116
def bitmap(s):
  im=Image.new('L',(W,H))
  ImageDraw.Draw(im).text((48,44),s,font=font,fill=255,anchor='lt')
  return (np.asarray(im)>=128)
base=bitmap('FortID{R3')
for trial in range(10):
  s='FortID{R3'+''.join(random.choice(ABC) for j in range(3))
  a=base.copy()
  for j,c in enumerate(s[9:]):a|=bitmap('FortID{R3'+' '*j+c)&~base
  assert np.array_equal(a,bitmap(s)),('NOT ADDITIVE',s,(a!=bitmap(s)).sum())
print('Glyph additivity verified',flush=True)
with open('78_bitmaps.txt','w') as f:
  print(W,H,len(ABC),3,file=f)
  yy,xx=np.where(base)
  print(len(xx),*(int(y*W+x) for y,x in zip(yy,xx)),file=f)
  for j in range(3):
    for c in ABC:
      g=bitmap('FortID{R3'+' '*j+c)&~base
      yy,xx=np.where(g)
      print(len(xx),*(int(y*W+x) for y,x in zip(yy,xx)),file=f)
  yy,xx=np.where(obs)
  print(len(xx),*(int((y+32)*W+x+41) for y,x in zip(yy,xx) if (x+41)<W),file=f)
print('Saved, positions 9-11 for',len(ABC),'characters')
