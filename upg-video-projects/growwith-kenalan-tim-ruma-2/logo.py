"""Logo utama GrowWith (wordmark + 2 ikon gigi; dari Dwi 30 Nov 2026) di atas tengah: lebar 220 px, y 110,
tanpa latar putih, dengan garis tepi putih sedang (±4 px) supaya bentuknya jelas di latar apa pun (permintaan Dwi)."""
from PIL import Image, ImageFilter
def siapkan(path, w=220, y=110, tebal=4):
    L=Image.open(path); L=L.resize((w,round(L.height*w/L.width)),Image.LANCZOS)
    p=tebal+4; B=Image.new('RGBA',(L.width+2*p,L.height+2*p),(0,0,0,0)); B.alpha_composite(L,(p,p))
    a=B.split()[3].point(lambda v:255 if v>90 else 0).filter(ImageFilter.MaxFilter(2*tebal+1)).filter(ImageFilter.GaussianBlur(0.8))
    o=Image.new('RGBA',B.size,(255,255,255,0)); o.putalpha(a)
    c=Image.new('RGBA',(1080,1920),(0,0,0,0)); x=(1080-B.width)//2; c.alpha_composite(o,(x,y)); c.alpha_composite(B,(x,y)); return c
