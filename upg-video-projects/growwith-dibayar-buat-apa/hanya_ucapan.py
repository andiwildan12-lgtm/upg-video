"""Sisakan hanya bunyi ucapan (Dwi, 3 Des 2026: "hilangkan bunyi selain bunyi yang menggunakan kata atau kalimat").
Deteksi ucapan dari energi pita suara manusia 150–2000 Hz (bunyi "ck" hampir tidak punya energi di pita ini):
bagian dengan energi pita < (puncak - 32 dB) lebih dari 60 ms dianggap bukan ucapan dan dibisukan (-60 dB), tepi 15 ms.
Pakai: python3 hanya_ucapan.py <in.wav> <out.wav>"""
import sys,wave,numpy as np
from scipy.signal import butter,sosfiltfilt
from scipy.ndimage import maximum_filter1d,uniform_filter1d
w=wave.open(sys.argv[1]);sr=w.getframerate();ch=w.getnchannels()
a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32).reshape(-1,ch)/32768
v=sosfiltfilt(butter(4,[150,2000],'bp',fs=sr,output='sos'),a.mean(1))
h=int(sr*0.005);n=len(v)//h
e=20*np.log10(np.sqrt((v[:n*h].reshape(n,h)**2).mean(1))+1e-9)
e=uniform_filter1d(e,5)                                # 25 ms
on=e>e.max()-32
on=maximum_filter1d(on.astype(float),13)               # ±30 ms di sekitar ucapan
# lubang < 60 ms di tengah ucapan ditutup
on=1-maximum_filter1d(1-on,1)
g=uniform_filter1d(on,3)
lo=10**(-60/20); g=lo+(1-lo)*g
gs=np.repeat(g,h);gs=np.concatenate([gs,np.full(len(a)-len(gs),gs[-1])])
b=a*gs[:,None]
print('ucapan %.0f%%'%(100*on.mean()))
w2=wave.open(sys.argv[2],'wb');w2.setnchannels(ch);w2.setsampwidth(2);w2.setframerate(sr)
w2.writeframes((np.clip(b,-1,1)*32767).astype(np.int16).tobytes());w2.close()
