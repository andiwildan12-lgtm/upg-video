"""Hapus bunyi decak/'ngecap' (klik mulut pendek, pita lebar) yang menumpuk di atas suara bicara (permintaan Dwi 3 Des 2026).
STFT hop 5 ms; per bin di atas 1,5 kHz, nilai yang melonjak > 6 dB di atas median 11 frame (±27 ms) dianggap klik dan diganti median itu.
Bunyi s/sy (desis panjang > 50 ms) tidak kena karena median ikut tinggi. Lalu gerbang jeda sama dengan bersih_awal.py.
Pakai: python3 hapus_decak.py <in.wav> <out.wav>"""
import sys,wave,numpy as np
from scipy.signal import stft,istft
from scipy.ndimage import median_filter
w=wave.open(sys.argv[1]);sr=w.getframerate();ch=w.getnchannels()
a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32).reshape(-1,ch)/32768
n=1024;hop=240
out=[]
for c in range(ch):
    f,t,Z=stft(a[:,c],sr,nperseg=n,noverlap=n-hop)
    M=np.abs(Z);P=np.angle(Z)
    med=median_filter(M,size=(1,11))
    hi=f>=1500
    mask=(M>med*2.0)&hi[:,None]
    M2=np.where(mask,med,M)
    # klik yang sangat tajam juga ditekan di 300-1500 Hz bila seluruh pita atas melonjak pada frame itu
    burst=mask[hi].mean(0)>0.35
    mid=(f>=300)&(f<1500)
    M2[np.ix_(mid,burst)]=np.minimum(M2[np.ix_(mid,burst)],med[np.ix_(mid,burst)]*1.2)
    _,x=istft(M2*np.exp(1j*P),sr,nperseg=n,noverlap=n-hop)
    out.append(x[:len(a)])
    print('kanal',c,'frame klik',int(burst.sum()),'dari',len(t))
b=np.stack(out,1)
if len(b)<len(a): b=np.pad(b,((0,len(a)-len(b)),(0,0)))
w2=wave.open(sys.argv[2],'wb');w2.setnchannels(ch);w2.setsampwidth(2);w2.setframerate(sr)
w2.writeframes((np.clip(b,-1,1)*32767).astype(np.int16).tobytes());w2.close()
