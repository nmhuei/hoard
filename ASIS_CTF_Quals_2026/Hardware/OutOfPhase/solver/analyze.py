import wave
import numpy as np
from scipy.signal import hilbert, butter, sosfilt
p='/home/light/Workspace/CTF/ASIS_CTF_Quals_2026/Hardware/OutOfPhase/challenge/extracted/OutOfPhase/capture.wav'
w=wave.open(p,'rb'); r=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)
# carrier estimate by fft
X=np.abs(np.fft.rfft(x*np.hanning(len(x))))
f=np.fft.rfftfreq(len(x),1/r)
inds=np.argsort(X[1:])[-20:]+1
print([(round(float(f[i]),2),int(X[i])) for i in inds[::-1]])
for fc in [1386,1471]:
 sos=butter(4,[fc-100,fc+100],btype='bandpass',fs=r,output='sos')
 z=hilbert(sosfilt(sos,x))
 ph=np.unwrap(np.angle(z))
 d=np.diff(ph)
 print('fc',fc,'phase',np.percentile(d,[1,25,50,75,99]))
 print('mean freq',np.mean(d)*r/(2*np.pi))
