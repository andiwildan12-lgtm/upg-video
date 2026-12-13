"""Tone GrowWith (panduan visual terpadu §10: candid, terang, natural, minim filter).
Per klip: white balance netral setengah jalan (gray-world 50%), terang rata-rata dinaikkan ke ±0,56, kontras & saturasi sedikit (1,04 / 1,06).
Gain dihitung sekali per klip dari beberapa frame, lalu dipakai sama untuk semua frame klip itu (tidak berkedip)."""
import numpy as np, cv2
def hitung(frames):
    f=np.concatenate([x.reshape(-1,3) for x in frames]).astype(np.float32)/255  # BGR
    m=f.mean(0); g=m.mean()
    wb=1+0.5*(g/np.maximum(m,1e-3)-1)
    y=(f*wb).clip(0,1)@np.array([0.114,0.587,0.299])
    gam=np.log(0.56)/np.log(max(min(np.median(y),0.9),0.1))
    gam=float(np.clip(gam,0.75,1.15))
    lut=np.zeros((3,256),np.uint8)
    x=np.arange(256)/255
    for c in range(3):
        v=(x*wb[c]).clip(0,1)**gam
        v=(v-0.5)*1.04+0.5
        lut[c]=(v.clip(0,1)*255).astype(np.uint8)
    return lut
def terapkan(fr,lut):
    o=np.empty_like(fr)
    for c in range(3): o[...,c]=cv2.LUT(fr[...,c],lut[c])
    h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.clip(h[...,1]*1.06,0,255)
    return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
