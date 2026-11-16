#!/usr/bin/env python3
"""Generate official what3words candidate triples near APK-native airport coordinates.

Depends on the independently published WhatFreeWords Python implementation.
The public archive is available at:
 https://cryptome.org/2021/04/whatfreewords-py.tar.gz
The extracted library must reside in script/whatfreewords-py.

Each output file contains sorted BIP39-compatible triples, one per line.
"""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "script" / "whatfreewords-py"))
sys.path.insert(0, str(ROOT / "solver"))
from whatfreewords import WhatFreeWords
from solve import WORDS

AIRPORTS = [
    ("ord", (41.991750, -87.889806)),
    ("lax", (33.941589, -118.408530)),
    ("msp", (44.884755, -93.222284)),
    ("jfk", (40.641311, -73.778139)),
]

def candidates_for(w3w, coord, radius_m=900.0):
    lat, lon = coord
    margin = 6.0
    m_per_deg = 111195.080233
    delta_lat = (radius_m + margin) / m_per_deg
    delta_lon = (radius_m + margin) / (m_per_deg * math.cos(math.radians(lat)))
    minlat, maxlat = lat - delta_lat, lat + delta_lat
    minlon, maxlon = lon - delta_lon, lon + delta_lon
    bidx = {s: i for i, s in enumerate(WORDS)}
    flags = [(word in bidx) for word in w3w.num2word]
    out = {}
    total_scanned = 0

    for Y in range(math.floor((minlat+90)*24), math.floor((maxlat+90)*24) + 1):
        nwidth = w3w.W(Y)
        y_min = max(0, math.floor(((minlat+90)*24-Y)*1546)-1)
        y_max = min(1545, math.ceil(((maxlat+90)*24-Y)*1546)+1)
        if y_max < y_min:
            continue
        y_range = []
        for y in range(y_min,y_max+1):
            square_lat = (Y + (y+.5)/1546) / 24 - 90
            lat_dist = (square_lat-lat)*m_per_deg
            if abs(lat_dist) <= radius_m+margin:
                y_range.append((y,square_lat,lat_dist))
        for X in range(math.floor((minlon+180)*24), math.floor((maxlon+180)*24)+1):
            x_min = max(0, math.floor(((minlon+180)*24-X)*nwidth)-1)
            x_max = min(nwidth-1, math.ceil(((maxlon+180)*24-X)*nwidth)+1)
            if x_max < x_min:
                continue
            q = w3w.XY2q(X,Y)
            for x in range(x_min,x_max+1):
                square_lon = (X + (x+.5)/nwidth) / 24 - 180
                lon_dist = (square_lon-lon)*m_per_deg*math.cos(math.radians(lat))
                if abs(lon_dist) > radius_m+margin:
                    continue
                for y,square_lat,lat_dist in y_range:
                    if lat_dist**2 + lon_dist**2 > (radius_m+margin)**2:
                        continue
                    total_scanned += 1
                    n = q+1546*x+y
                    m = w3w.n2m(n)
                    i,j,k = w3w.m2ijk(m)
                    if flags[i] and flags[j] and flags[k]:
                        s = ".".join([w3w.num2word[z] for z in (i,j,k)])
                        out[s] = (square_lat,square_lon)
    return out,total_scanned


def main():
    w3w = WhatFreeWords()
    for name,coords in AIRPORTS:
        hits,total = candidates_for(w3w, coords)
        path = ROOT / "script" / (name + ".txt")
        path.write_text("# generated from 900m + 6m margin of " + name.upper() + "\n" + "\n".join(sorted(hits)) + "\n")
        print(f"{name.upper()}: scanned {total:,} squares; found {len(hits)} 3-word BIP39 combinations; saved {path}",flush=True)
        for s in sorted(hits)[:8]:
            print("   ",s,tuple(round(v,6) for v in hits[s]))

if __name__=="__main__":
    main()
