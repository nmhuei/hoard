import re
from pathlib import Path
from PIL import Image
s=Path('/home/light/Workspace/CTF/ASIS_CTF_Quals_2026/Reverse/Beyond_the_fourth_wall/challenge/Beyond/scouting_report.c').read_text(errors='ignore')
vals=[len(m.group(2)) for m in re.finditer(r'\(void\)\(([^)]*)\);/\*(x+)\*/',s)]
# try 2-bit pixels
pix=[(v-3)//4 for v in vals]
for inv in (0,1):
 for w in [453,579,578]:
  h=(len(pix)+w-1)//w
  im=Image.new('L',(w,h),255)
  for i,v in enumerate(pix):
   im.putpixel((i%w,i//w),0 if (v^inv) else 255)
  im.save(f'/tmp/img_{w}_{inv}.png')
print('done')
