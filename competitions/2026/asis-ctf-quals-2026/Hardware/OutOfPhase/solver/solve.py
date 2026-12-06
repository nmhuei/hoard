#!/usr/bin/env python3
import os, wave, itertools
import numpy as np
from scipy.signal import hilbert

SRC='challenge/extracted/OutOfPhase/capture.wav'
OUT='flag.txt'

def main():
    with wave.open(SRC,'rb') as w:
        fs=w.getframerate()
        x=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(float)
    analytic=hilbert(x)
    phase=np.unwrap(np.angle(analytic))
    freq=np.diff(phase)*fs/(2*np.pi)
    fc=float(np.median(freq[(freq>500)&(freq<3000)]))
    # remove carrier
    phase=phase-2*np.pi*fc*np.arange(len(phase))/fs
    best=[]
    for step in range(8,257):
        symbols=[]
        for off in range(step):
            s=[]
            for i in range(off,len(phase)-step,step):
                v=np.mean(np.exp(1j*phase[i:i+step]))
                s.append(1 if np.real(v)>0 else 0)
            for inv in (0,1):
                bits=[b^inv for b in s]
                for shift in range(8):
                    bb=bits[shift:]
                    data=bytes(int(''.join(map(str,bb[i:i+8])),2) for i in range(0,len(bb)-7,8))
                    score=sum(c in range(32,127) for c in data)
                    if b'ASIS{' in data or score>len(data)*0.9:
                        best.append(data)
    for d in best:
        if b'ASIS{' in d:
            flag=d[d.find(b'ASIS{'):d.find(b'}')+1].decode(errors='ignore')
            open(OUT,'w').write(flag+'\n')
            print(flag)
            return
    print('no flag')

if __name__=='__main__': main()
