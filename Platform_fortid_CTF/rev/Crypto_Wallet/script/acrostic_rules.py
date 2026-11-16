#!/usr/bin/env python3
"""Look for airport-code acrostic rules in offline what3words 900m circles.

Each 3-word address may be scored by its initials against the airport's
IATA code; allow all what3words words, not just BIP39.
This only generates possible rule candidates; exact wallet check is separate.
"""
import sys
import math
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/"whatfreewords-py"))
from whatfreewords import WhatFreeWords
from generate_pools import AIRPORTS

R=900.0
DEG_M=111195.080233
w=WhatFreeWords()

def all_near(coord):
    lat,lon=coord
    dl=(R+6)/DEG_M
    dlon=(R+6)/(DEG_M*math.cos(math.radians(lat)))
    hits={}
    for Y in range(math.floor((lat-dl+90)*24),math.floor((lat+dl+90)*24)+1):
        width=w.W(Y)
        ym=max(0,math.floor(((lat-dl+90)*24-Y)*1546)-1)
        yM=min(1545,math.ceil(((lat+dl+90)*24-Y)*1546)+1)
        ys=[]
        for y in range(ym,yM+1):
            cy=(Y+(y+.5)/1546)/24-90
            dy=(cy-lat)*DEG_M
            if abs(dy)<R+6:ys.append((y,dy,cy))
        for X in range(math.floor((lon-dlon+180)*24),math.floor((lon+dlon+180)*24)+1):
            xm=max(0,math.floor(((lon-dlon+180)*24-X)*width)-1)
            xM=min(width-1,math.ceil(((lon+dlon+180)*24-X)*width)+1)
            if xm>xM:continue
            q=w.XY2q(X,Y)
            for x in range(xm,xM+1):
                cx=(X+(x+.5)/width)/24-180
                dx=(cx-lon)*DEG_M*math.cos(math.radians(lat))
                if abs(dx)>R+6:continue
                for y,dy,cy in ys:
                    dist=math.hypot(dx,dy)
                    if dist>R:continue
                    ind=w.m2ijk(w.n2m(q+x*1546+y))
                    words=tuple(w.num2word[v] for v in ind)
                    hits[words]=dist
    return hits

def initials(wordtuple):
    return "".join(x[0] for x in wordtuple)

def main():
    for code,center in AIRPORTS:
        h=all_near(center)
        exact=sorted([(d,t) for t,d in h.items() if initials(t)==code],key=lambda z:z[0])
        upper=code.upper()
        reversed_code=code[::-1]
        reverse=sorted([(d,t) for t,d in h.items() if initials(t)==reversed_code],key=lambda z:z[0])
        two=sorted([(d,t) for t,d in h.items() if sum(x==y for x,y in zip(initials(t),code))>=2],key=lambda z:z[0])
        print(code.upper(),len(h),"complete 900m squares",flush=True)
        print(" EXACT",len(exact),exact[:12],flush=True)
        print(" REVERSED",len(reverse),reverse[:12],flush=True)
        print(" TWO INITIALS",len(two),two[:12],flush=True)
        (HERE/f"{code}_initials.txt").write_text("\n".join(".".join(t) for d,t in exact)+"\n")

if __name__=="__main__":main()
