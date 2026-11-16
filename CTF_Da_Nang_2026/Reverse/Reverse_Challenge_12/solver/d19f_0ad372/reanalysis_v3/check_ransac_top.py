import re, requests, urllib3, time
from pathlib import Path
urllib3.disable_warnings()
text=Path('/home/light/Workspace/CTF/CTF_Da_Nang_2026/Reverse/Reverse_Challenge_12/solver/d19f_0ad372/reanalysis_v3/affine_bias_decode_ransac_top.txt').read_text()
# prioritize high score then low err
rows=[]
for line in text.splitlines():
    m=re.search(r'err=([0-9.e+-]+) score=\s*(-?\d+).* s=(.+)$', line)
    if not m: continue
    err=float(m.group(1)); score=int(m.group(2)); raw=m.group(3)
    try: s=eval(raw)
    except Exception: continue
    if len(s)==16: rows.append((-score,err,s,line))
rows=sorted(rows)[:8]
url='https://d19f0767-2712-4178-a6a2-8abd353a8984.172.31.102.101.nip.io/api/verify'
for _,err,s,line in rows[:6]:
    r=requests.post(url,json={'password':s},verify=False,timeout=4)
    print(repr(s), 'err',err, r.status_code, r.text.strip())
    time.sleep(0.12)
