"""Bersihkan suara klip awal (permintaan Dwi 3 Des 2026: suara 'ngecap' dihilangkan, fokus ke suara pertanyaan).
1) highpass 90 Hz + adeclick (klik/decak mulut) + afftdn ringan (desis ruangan)
2) gerbang: di luar bagian berbicara (energi < -30 dB, dijaga 120 ms) suara diturunkan 30 dB.
Pakai: python3 bersih_awal.py <awal.MOV> <mulai> <durasi> <out.wav>"""
import subprocess,sys,wave,numpy as np
src,t0,dur,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
sr=48000
raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(dur),'-i',src,'-af','highpass=f=90,adeclick=w=55:o=75:t=2,adeclick=w=20:o=50:t=2,afftdn=nr=10:nf=-45',
    '-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout
a=np.frombuffer(raw,np.float32).reshape(-1,2).copy()
h=int(0.01*sr); m=a.mean(1); n=len(m)//h
e=np.array([20*np.log10(np.sqrt((m[i*h:(i+1)*h]**2).mean())+1e-9) for i in range(n)])
on=e>-30
k=12; g=np.zeros(n)
for i in np.where(on)[0]: g[max(0,i-k):i+k+1]=1
g=np.convolve(g,np.ones(5)/5,'same')           # transisi halus 50 ms
lo=10**(-30/20); gain=lo+(1-lo)*g
gs=np.repeat(gain,h); gs=np.concatenate([gs,np.full(len(a)-len(gs),gs[-1])])
a*=gs[:,None]
w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes()); w.close()
print('ok bicara %.0f%%'%(100*g.mean()))
