"""Logo GrowWith (dari Dwi, 30 Nov 2026) di atas tengah: lebar 330 px, y 120, cahaya putih halus di belakang supaya terbaca di latar gelap/ramai."""
from PIL import Image, ImageFilter
def siapkan(path):
    L=Image.open(path); w=330; L=L.resize((w,round(L.height*w/L.width)),Image.LANCZOS)
    a=L.split()[3].filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(8))
    g=Image.new('RGBA',L.size,(255,255,255,0)); g.putalpha(a.point(lambda v:min(255,int(v*1.6))))
    c=Image.new('RGBA',(1080,1920),(0,0,0,0)); x=(1080-w)//2; c.alpha_composite(g,(x,120)); c.alpha_composite(L,(x,120)); return c
