"""Hapus bunyi "ck" (decak mulut) yang menumpuk di atas suara bicara (Dwi, 3 Des 2026: detik 0–9 bagian pertanyaan).
Klik = lonjakan sangat pendek (<= 8 ms) di pita atas 2 kHz yang > R kali median sekitarnya (±25 ms).
Di titik klik, komponen di atas 2 kHz dibuang (diganti versi lowpass) dengan jendela halus; suara vokal (di bawah 2 kHz) tetap.
Pakai: python3 hapus_ck.py <in.wav> <out.wav> [R=3.5] [sampai_detik=9.6]"""
import sys,wave,numpy as np
from scipy.signal import butter,sosfiltfilt
from scipy.ndimage import median_filter,maximum_filter1d,uniform_filter1d
w=wave.open(sys.argv[1]);sr=w.getframerate();ch=w.getnchannels()
a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32).reshape(-1,ch)/32768
R=float(sys.argv[3]) if len(sys.argv)>3 else 3.5; T=float(sys.argv[4]) if len(sys.argv)>4 else 9.6
hp=sosfiltfilt(butter(4,2000,'hp',fs=sr,output='sos'),a,axis=0)
lo=a-hp
m=np.abs(hp).mean(1)
d=int(sr*0.0005); n=len(m)//d
env=m[:n*d].reshape(n,d).max(1)                      # 0,5 ms
med=median_filter(env,size=101)                       # ±25 ms
spike=(env>R*med)&(env>10**(-55/20))
# hanya lonjakan pendek: lebar <= 8 ms
wid=uniform_filter1d(spike.astype(float),17)*17      # jumlah lonjakan dalam 8,5 ms
cand=spike&(wid<=16)
cand[int(T/0.0005):]=False
mask=maximum_filter1d(cand.astype(float),9)            # lebarkan ±2 ms
mask=uniform_filter1d(mask,5)                          # tepi halus
g=np.repeat(mask,d); g=np.concatenate([g,np.zeros(len(a)-len(g))])[:,None]
b=a-hp*g
# hitung jumlah klik
ev=np.diff(np.concatenate([[0],cand.astype(int)]))
print('klik terdeteksi:',int((ev==1).sum()))
w2=wave.open(sys.argv[2],'wb');w2.setnchannels(ch);w2.setsampwidth(2);w2.setframerate(sr)
w2.writeframes((np.clip(b,-1,1)*32767).astype(np.int16).tobytes());w2.close()
