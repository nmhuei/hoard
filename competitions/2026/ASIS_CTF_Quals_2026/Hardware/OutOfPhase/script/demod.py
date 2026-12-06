import wave,numpy as np
x=np.frombuffer(wave.open('challenge/extracted/OutOfPhase/capture.wav','rb').readframes(533226),dtype='<i2')
for freq in [1650,1850,1250]:
 bits=[]; ph=[]
 for off in range(0,len(x)-159,160):
  t=np.arange(160); z=np.sum(x[off:off+160]*np.exp(-2j*np.pi*freq*t/8000))
  ph.append(np.angle(z)); bits.append(1 if np.cos(np.angle(z))<0 else 0)
 print('freq',freq, [round(v,2) for v in ph[:20]])
 for inv in [0,1]:
  out=bytes(int(''.join(str(v^inv) for v in bits[i:i+8]),2) for i in range(0,len(bits)-7,8))
  print(inv,out[:80])
