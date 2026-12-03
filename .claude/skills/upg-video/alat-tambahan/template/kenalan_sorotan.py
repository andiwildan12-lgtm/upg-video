# Alat tambahan C: perkenalan dokter "sorotan". Pakai: python3 kenalan_sorotan.py C <folder-kerja>  (C = sorotan, gaya resmi; A/B = alternatif yang tidak dipilih Dir)
# Isi folder kerja: fr/%03d.jpg (frame 1080x1920 potongan dokter), masks.npy (rembg u2net_human_seg, uint8, buang potongan di atas kepala), sub/p_*.png (lapisan subtitle), txt_C.png (judul dari alt_text.html), out/.
import glob, sys, numpy as np
from PIL import Image, ImageFilter
W=(sys.argv[2].rstrip('/')+'/') if len(sys.argv)>2 else 'work/alt/'  # folder kerja: fr/ (frame), masks.npy, sub/, txt_*.png, out/
fs=sorted(glob.glob(W+'fr/*.jpg')); M=np.load(W+'masks.npy').astype(np.float32)/255
subs=sorted(glob.glob(W+'sub/p_*.png'))
cl=lambda x:max(0.,min(1.,x)); eio=lambda x:(lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2)(cl(x)); eo=lambda x:1-(1-cl(x))**3
FX,FY=520,860
def zoom(img,z,fx=FX,fy=FY):
    w,h=1080/z,1920/z; x0=min(max(fx-w*0.5,0),1080-w); y0=min(max(fy-h*0.42,0),1920-h)
    return img.resize((1080,1920),Image.LANCZOS,box=(x0,y0,x0+w,y0+h))
def rgba(p): return Image.open(p).convert('RGBA')
def over(base,top,a=1.0,dy=0):
    if a<=0: return base
    t=top.copy()
    if a<1: t.putalpha(t.getchannel('A').point(lambda v:int(v*a)))
    base.alpha_composite(t,(0,int(dy))); return base
def grade(arr,b,sat):
    g=arr.mean(2,keepdims=True); return (g+(arr-g)*sat)*b
txt={k:rgba(W+f'txt_{k}.png') for k in 'ABC'}
def frame(i): return np.asarray(Image.open(fs[min(i,len(fs)-1)]).convert('RGB'),dtype=np.float32)
v=sys.argv[1]
# B: siapkan garis tepi untuk frame beku
FR=24
if v=='B':
    m=Image.fromarray((M[FR]*255).astype(np.uint8)).resize((540,960))
    d=m.filter(ImageFilter.MaxFilter(9)).resize((1080,1920))
    ring=np.clip(np.asarray(d,np.float32)/255-M[FR],0,1)
    glow=np.asarray(Image.fromarray((ring*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10)),np.float32)/255
for i in range(120):
    t=i/30; out=None
    if v=='A':
        F=frame(i);m=M[i][...,None]; dim=1-0.22*eo((t-0.2)/0.5)*(1-eo((t-3.5)/0.4))
        bg=Image.fromarray(np.clip(grade(F,dim,1-0.3*(1-dim)/0.22),0,255).astype(np.uint8)).convert('RGBA')
        a=eo((t-0.3)/0.4)*(1-eo((t-3.4)/0.3)); over(bg,txt['A'],a,(1-eo((t-0.3)/0.5))*40)
        doc=Image.fromarray(np.concatenate([F,m*255],2).astype(np.uint8),'RGBA'); bg.alpha_composite(doc)
        out=zoom(bg,1+0.18*eio(t/4))
    elif v=='B':
        frozen=0.8<=t<2.2
        F=frame(FR if frozen else i); m=M[FR if frozen else i][...,None]
        if frozen:
            k=eo((t-0.8)/0.2)*(1-eo((t-2.05)/0.15))
            arr=F*(1-m)*1.0; arr=grade(F,1-0.45*k,1-0.7*k)*(1-m)+F*m
            g=glow[...,None]*1.0; r=ring[...,None]
            arr=arr*(1-r*k)+255*r*k; arr=arr+np.array([255,210,120])*g*0.55*k
            img=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert('RGBA')
            z=1.04+0.14*eo((t-0.8)/0.18)
        else:
            img=Image.fromarray(F.astype(np.uint8)).convert('RGBA')
            z=1+0.04*cl(t/0.8) if t<0.8 else 1.18-0.18*eo((t-2.2)/0.35)
        out=zoom(img,z)
        la=eo((t-0.95)/0.25)*(1-eo((t-2.05)/0.15))
        if la>0: over(out,txt['B'],la,0) if True else None; 
        if la>0:
            out=out; 
    elif v=='C':
        F=frame(i);m=M[i][...,None]; k=eo((t-0.3)/0.5)*(1-eo((t-3.5)/0.45))
        halo=np.asarray(Image.fromarray((M[i]*255).astype(np.uint8)).resize((270,480)).filter(ImageFilter.GaussianBlur(14)).resize((1080,1920)),np.float32)[...,None]/255
        arr=grade(F,1-0.55*k,1-0.45*k)*(1-m)+F*m + np.array([255,190,60])*np.clip(halo-m,0,1)*0.35*k
        img=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert('RGBA')
        out=zoom(img,1+0.15*eio(t/4))
        a=eo((t-0.5)/0.35)*(1-eo((t-3.45)/0.3)); over(out,txt['C'],a,(1-eo((t-0.5)/0.45))*30)
    if v=='B':
        la=eo((t-0.95)/0.25)*(1-eo((t-2.05)/0.15))
        if la>0:
            tb=txt['B'].copy(); tb.putalpha(tb.getchannel('A').point(lambda q:int(q*la)))
            out.alpha_composite(tb,(int(-(1-eo((t-0.95)/0.3))*120),0))
    out.alpha_composite(rgba(subs[i]))
    out.convert('RGB').save(W+f'out/{v}_{i:03d}.jpg',quality=92)
print(v,'ok')
