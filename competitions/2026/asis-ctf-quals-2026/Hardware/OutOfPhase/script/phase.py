import wave,numpy as np
x=np.frombuffer(wave.open('challenge/extracted/OutOfPhase/capture.wav','rb').readframes(533226),dtype='<i2')
for freq in [1000,1200,1250,1650,1850]:
 ph=[]
 for off in range(0,len(x)-159,160):
  t=np.arange(160); z=np.sum(x[off:off+160]*np.exp(-2j*np.pi*freq*t/8000)); ph.append(np.angle(z))
 d=np.unwrap(ph); diff=np.angle(np.exp(1j*np.diff(ph)))
 print('freq',freq,'phase bins',np.histogram(np.array(ph),8,(-3.2,3.2))[0].tolist())
 print('diff bins',np.histogram(diff,8,(-3.2,3.2))[0].tolist())
 bits=[1 if v>0 else 0 for v in diff]
 out=bytes(int(''.join(str(v) for v in bits[i:i+8]),2) for i in range(0,len(bits)-7,8))
 print(out[:80])
