#!/usr/bin/env python3
"""Generate what3words phrases near the four exact APK-native coordinates.

Unlike generate_pools.py this deliberately does NOT require each word
to be in the BIP39 wordlist: the APK accepts some such phrases due to
its missing-word bug.
"""
import math,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/"whatfreewords-py"))
from whatfreewords import WhatFreeWords
from generate_pools import AIRPORTS
from nearest_pools import meters

def get_nearest(w, coords, count):
    lat,lon=coords
    # Sample every 1.6m, much smaller than one official 3m x 3m grid.
    radius=max(60., math.sqrt(count)*7.)
    latstep=1.6/111195.08
    lonstep=1.6/(111195.08*math.cos(math.radians(lat)))
    n=int(math.ceil(radius/1.6))
    results={}
    for a in range(-n,n+1):
        if abs(a*1.6)>radius:continue
        for b in range(-n,n+1):
            if (a*a+b*b)*1.6**2>radius**2:continue
            p=(lat+a*latstep,lon+b*lonstep)
            s=w.latlon2words(*p)
            if s in results:continue
            q=w.words2latlon(s)
            results[s]=meters(lat,lon,*q)
    return sorted(((distance,s) for s,distance in results.items()))

def main(count):
    w=WhatFreeWords()
    for name,coords in AIRPORTS:
        nearest=get_nearest(w,coords,count)
        assert len(nearest)>=count
        p=HERE/f"{name}_any_nearest_{count}.txt"
        p.write_text("\n".join(s for _,s in nearest[:count])+"\n")
        print(name,len(nearest),"unique squares",count,"chosen","closest:",nearest[:4],flush=True)

if __name__=="__main__":
    main(int(sys.argv[1]) if len(sys.argv)>1 else 20)
