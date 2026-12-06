import wave, numpy as np
w=wave.open('/work/handout/chal.wav')
sr=w.getframerate(); n=w.getnframes()
a=np.frombuffer(w.readframes(n),dtype=np.int16).astype(np.float64)
# global spectrum
sp=np.abs(np.fft.rfft(a))
fr=np.fft.rfftfreq(len(a),1/sr)
# energy in bands
for lo,hi in [(0,500),(500,2000),(2000,6000),(6000,12000),(12000,18000),(18000,24000),(23000,24000)]:
    m=(fr>=lo)&(fr<hi)
    print(f"{lo:>6}-{hi:<6} Hz  energy {sp[m].sum():.3e}")
# top peaks
idx=np.argsort(sp)[-20:][::-1]
print("\nTop 20 freq peaks (Hz, mag):")
for i in idx:
    print(f"  {fr[i]:8.1f}  {sp[i]:.3e}")
# is signal band-limited? where does energy drop
print("\ncumulative energy 50/90/99%:")
ce=np.cumsum(sp**2); ce/=ce[-1]
for p in [0.5,0.9,0.99,0.999]:
    k=np.searchsorted(ce,p); print(f"  {p*100}% by {fr[k]:.0f} Hz")
