#!/usr/bin/env python3
"""Find official what3words squares inside each 900m airport circle with
three word-initials corresponding to that airport's IATA code.

No published CTF solution or writeup is used.
"""
import sys, math
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/"whatfreewords-py"))
from whatfreewords import WhatFreeWords
from generate_pools import AIRPORTS
from nearest_pools import meters

RADIUS=900.
def scan(w, coordinate, prefix):
    lat, lon=coordinate
    lat_unit=111195.080233
    dlat=(RADIUS+7)/lat_unit
    dlon=(RADIUS+7)/(lat_unit*math.cos(math.radians(lat)))
    words=w.num2word
    # In a fixed 1/24-deg region, each coordinate maps to a unique integer.
    groups={}
    scanned=0
    for Y in range(math.floor((lat-dlat+90)*24),math.floor((lat+dlat+90)*24)+1):
        width=w.W(Y)
        for X in range(math.floor((lon-dlon+180)*24),math.floor((lon+dlon+180)*24)+1):
            try: q=w.XY2q(X,Y)
            except ValueError:continue
            ymin=max(0,math.floor(((lat-dlat+90)*24-Y)*1546)-1)
            ymax=min(1545,math.ceil(((lat+dlat+90)*24-Y)*1546)+1)
            xmin=max(0,math.floor(((lon-dlon+180)*24-X)*width)-1)
            xmax=min(width-1,math.ceil(((lon+dlon+180)*24-X)*width)+1)
            if xmax<xmin or ymax<ymin:continue
            for x in range(xmin,xmax+1):
                gridlon=(X+(x+.5)/width)/24-180
                dx=(gridlon-lon)*lat_unit*math.cos(math.radians(lat))
                if abs(dx)>RADIUS+7:continue
                for y in range(ymin,ymax+1):
                    gridlat=(Y+(y+.5)/1546)/24-90
                    dy=(gridlat-lat)*lat_unit
                    dist=math.hypot(dx,dy)
                    if dist>RADIUS+7:continue
                    scanned+=1
                    m=w.n2m(q+x*1546+y)
                    i,j,k=w.m2ijk(m)
                    if words[i][0]==prefix[0] and words[j][0]==prefix[1] and words[k][0]==prefix[2]:
                        triplet=".".join((words[i],words[j],words[k]))
                        groups[triplet]=dist
    return sorted(((dist,t) for t,dist in groups.items())),scanned

def main():
    w=WhatFreeWords()
    for airport,point in AIRPORTS:
        candidates,scanned=scan(w,point,airport)
        path=HERE/f"{airport}_initials.txt"
        path.write_text("\n".join(t for d,t in candidates)+"\n")
        print(airport,scanned,"squares",len(candidates),"matching IATA initial triplets",flush=True)
        for d,t in candidates[:15]:
            print(" ",round(d,1),t,flush=True)

if __name__=="__main__":main()
