from PIL import Image
import numpy as np, wave, struct
from scipy.signal import istft
im=np.array(Image.open('work/braille.png').convert('L'))
# crop/resize to make spectrogram; white=0, black=energy
mag=(255-im)/255.0
mag=np.flipud(mag)
# scale frequencies to improve
_,audio=istft(mag*1, nperseg=256, noverlap=192)
with wave.open('work/inverse.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050)
    w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x))*32767)) for x in audio))
print(len(audio))
