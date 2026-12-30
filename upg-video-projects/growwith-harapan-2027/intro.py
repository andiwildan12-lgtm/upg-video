# Pembuka montase cepat 8 orang + kilatan cahaya hangat ke klip pertama (V12, contoh video WhatsApp 30 Des dari Dwi)
import json,subprocess,urllib.parse
from PIL import Image,ImageDraw,ImageFilter
from data import KLIP
A='/home/user/upg-video/aset-drive/growwith-harapan2027'; K='kerja/b'
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
def sh(*a): subprocess.run(a,check=True)
def ff(*a): sh('ffmpeg','-v','error','-y',*a)
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
FR=8/30  # 8 frame per orang
h=urllib.parse.quote(json.dumps({}))
open(f'{K}/i.js','w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});"
  f"await p.goto('file://'+process.cwd()+'/overlay.html?intro#{h}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({{path:'{K}/intro.png',omitBackground:true}});await b.close()}})()")
sh('node',f'{K}/i.js')
ins=[];fc=[]
for i,k in enumerate(KLIP):
    t=k['a']+0.5*(k['b']-k['a']); ins+=['-ss',f'{t:.2f}','-t','0.5','-i',f"{A}/IMG_{k['f']}.MOV"]
    fc.append(f"[{i}:v]scale=1080:1920,{TM},fps=30,trim=end_frame=8,setpts=PTS-STARTPTS[c{i}]")
n=len(KLIP); fc.append(''.join(f'[c{i}]' for i in range(n))+f"concat=n={n}:v=1:a=0,eq=brightness='"+"+".join(f"0.55*exp(-pow((t-{c*FR:.4f})/0.03,2))" for c in range(1,n))+f"':eval=frame[m];[m][{n}:v]overlay=0:0,format=yuv420p[v]")
ff(*ins,'-i',f'{K}/intro.png','-f','lavfi','-t',str(n*FR),'-i','anullsrc=r=48000:cl=stereo','-filter_complex',';'.join(fc),'-map','[v]','-map',f'{n+1}:a','-shortest','-c:v','libx264','-crf','17','-preset','fast','-c:a','aac','-b:a','192k','-ar','48000',f'{K}/intro.mp4')
# cahaya bocor: gradasi hangat oranye -> kuning -> putih di tengah
W,H=1080,1920; im=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(im)
for r,c in [(1500,(242,134,33)),(1050,(255,170,60)),(700,(255,215,140)),(380,(255,250,235))]: d.ellipse([W*0.3-r,H*0.35-r,W*0.3+r,H*0.35+r],fill=c)
im.filter(ImageFilter.GaussianBlur(160)).save(f'{K}/leak.png')
J=dur(f'{K}/intro.mp4'); E=['-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-ac','2']
def leak(src,out,c):  # c = waktu puncak kilatan di klip ini
    w=f"exp(-pow((T-{c:.3f})/0.085,2))"
    fc=(f"[0:v]format=gbrp[g];[1:v]format=gbrp[l];[g][l]blend=all_expr='255-(255-A)*(255-B*{w})/255':shortest=1,format=yuv420p[v]")
    ff('-i',src,'-loop','1','-framerate','30','-i',f'{K}/leak.png','-filter_complex',fc,'-map','[v]','-map','0:a',*E,out)
leak(f'{K}/intro.mp4',f'{K}/intro_l.mp4',J)      # puncak di akhir montase
leak(f'{K}/seg0a.mp4',f'{K}/seg0a_l.mp4',0.0)    # lalu meredup di awal klip Tari
L=open(f'{K}/list.txt').read().replace("file 'seg0a.mp4'","file 'intro_l.mp4'\nfile 'seg0a_l.mp4'",1)
open(f'{K}/list3.txt','w').write(L)
ff('-f','concat','-safe','0','-i',f'{K}/list3.txt','-c','copy',f'{K}/isi3.mp4')
print('ok intro',J,'total',dur(f'{K}/isi3.mp4'))
