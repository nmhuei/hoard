import wave, numpy as np, sys
w=wave.open('/work/handout/chal.wav')
sr=w.getframerate(); n=w.getnframes()
a=np.frombuffer(w.readframes(n),dtype=np.int16).astype(np.float64)
print("samples",len(a),"sr",sr,"dur",len(a)/sr)
print("min/max/mean",a.min(),a.max(),a.mean())

# Energy envelope per 10ms window -> detect silence gaps (morse-ish)
win=int(sr*0.01)
env=np.array([np.sqrt(np.mean(a[i:i+win]**2)) for i in range(0,len(a)-win,win)])
print("env min/max",env.min(),env.max())
thr=env.max()*0.15
onoff=(env>thr).astype(int)
# print run-length of on/off
runs=[]
cur=onoff[0]; cnt=1
for v in onoff[1:]:
    if v==cur: cnt+=1
    else: runs.append((cur,cnt)); cur=v; cnt=1
runs.append((cur,cnt))
print("num runs",len(runs))
print("first 60 runs (state,len_in_10ms):",runs[:60])

# Dominant frequency per 50ms slice
slc=int(sr*0.05)
freqs=np.fft.rfftfreq(slc,1/sr)
print("\nDominant freq per 50ms slice (first 80):")
doms=[]
for i in range(0,len(a)-slc,slc):
    seg=a[i:i+slc]*np.hanning(slc)
    sp=np.abs(np.fft.rfft(seg))
    k=np.argmax(sp)
    doms.append(int(freqs[k]))
print(doms[:80])
