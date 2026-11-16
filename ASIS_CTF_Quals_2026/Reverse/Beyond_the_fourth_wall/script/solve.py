import re,itertools
p='/home/light/Workspace/CTF/ASIS_CTF_Quals_2026/Reverse/Beyond_the_fourth_wall/challenge/Beyond/scouting_report.c'
s=open(p).read()
xs=[len(x) for x in re.findall(r'/\*(x+)\*/',s)]
vals=sorted(set(xs))
for perm in itertools.permutations(range(4)):
    for rev in (False, True):
        m=dict(zip(vals,perm))
        bits=''.join(format(m[x],'02b') for x in xs)
        if rev: bits=bits[::-1]
        out=''.join(chr(int(bits[i:i+8],2)) for i in range(0,len(bits)-7,8))
        if 'ASIS{' in out or 'FLAG{' in out:
            print(out[:500])
            open('/home/light/Workspace/CTF/ASIS_CTF_Quals_2026/Reverse/Beyond_the_fourth_wall/flag.txt','w').write(out[out.find('ASIS{'):out.find('}',out.find('ASIS{'))+1])
