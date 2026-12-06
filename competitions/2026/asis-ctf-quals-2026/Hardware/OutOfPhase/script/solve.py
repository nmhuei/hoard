#!/usr/bin/env python3
import wave, struct, math, os
from collections import Counter

WAV='/home/light/Workspace/CTF/ASIS_CTF_Quals_2026/Hardware/OutOfPhase/script/extract/OutOfPhase/capture.wav'

def tone(chunk, rate):
    n=len(chunk)
    best=(0,0)
    for k in range(1,n//2):
        re=im=0.0
        for i,x in enumerate(chunk):
            a=2*math.pi*k*i/n
            re+=x*math.cos(a); im-=x*math.sin(a)
        p=re*re+im*im
        if p>best[1]: best=(k,p)
    return round(best[0]*rate/n)

def main():
    with wave.open(WAV,'rb') as w:
        rate=w.getframerate(); frames=w.readframes(w.getnframes())
    samples=list(struct.unpack('<%dh'%(len(frames)//2),frames))
    # encoder uses 160 sample symbols
    syms=[]
    for i in range(0,len(samples)-160+1,160):
        syms.append(tone(samples[i:i+160],rate))
    print('symbols',len(syms),'top',Counter(syms).most_common(20))
    open('/tmp/ooph_symbols.txt','w').write('\n'.join(map(str,syms)))
    # map tones into alphabet indices and dump candidates
    tones=sorted(set(syms))
    print('tones',tones)
    for rev in (False,True):
        mp={t:i for i,t in enumerate(tones[::-1] if rev else tones)}
        bits=''.join(format(mp[t]&0xff,'08b') for t in syms)
        out=bytes(int(bits[i:i+8],2) for i in range(0,len(bits)-7,8))
        print('candidate',rev,out[:64])

if __name__=='__main__': main()
