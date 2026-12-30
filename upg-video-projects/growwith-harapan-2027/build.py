"""Render GrowWith 'Harapan 2027 (versi jujur)' sesuai rancangan V1 (ACC Dwi 30 Des 2026)."""
import json,subprocess,urllib.parse,os,sys
from data import KLIP
A='/home/user/upg-video/aset-drive/growwith-harapan2027'; SFX='../growwith-hari-pertama/aset/sfx'
K='kerja/b'; os.makedirs(K,exist_ok=True)
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
PD=1.0  # durasi reaksi
def sh(*a): subprocess.run(a,check=True)
def ff(*a): sh('ffmpeg','-v','error','-y',*a)
# 1) PNG overlay
js=["const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.setContent('');"]
def png(name,q):
    h=urllib.parse.quote(json.dumps(q))
    js.append(f"await p.goto('file://'+process.cwd()+'/overlay.html?{name}#{h}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(100);await p.screenshot({{path:'{K}/{name}.png',omitBackground:true}});")
for k in KLIP:
    for i,(s0,s1,t) in enumerate(k['subs']): png(f"s{k['f']}{'h' if k.get('hook') else ''}_{i}",dict(n=k['n'],r=k['r'],s=t))
    if not k.get('hook'): png(f"p{k['f']}",dict(n=k['n'],r=k['r'],p=k['punch']))
js.append("await b.close()})()"); open(f'{K}/o.js','w').write(''.join(js)); sh('node',f'{K}/o.js')
AF="highpass=f=90,afftdn=nf=-25,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,aformat=channel_layouts=stereo"
segs=[]
ONLY=__import__('os').environ.get('ONLY')
for idx,k in enumerate(KLIP):
    if ONLY is not None and str(idx) not in ONLY.split(','):
        segs+=[f'seg{idx}a.mp4']+([] if k.get('hook') else [f'seg{idx}b.mp4']); continue
    f=k['f']; src=f"{A}/IMG_{f}.MOV"; a,b=k['a'],k['b']
    parts=[(a,k['cut'][0]),(k['cut'][1],b)] if 'cut' in k else [(a,b)]
    def rel(t):  # waktu sumber -> waktu segmen
        o=0
        for p0,p1 in parts:
            if t<=p1: return o+max(0,t-p0)
            o+=p1-p0
        return o
    dur=sum(p1-p0 for p0,p1 in parts)
    # video+audio bicara
    fc=[]; vl=[]; al=[]
    for j,(p0,p1) in enumerate(parts):
        fc.append(f"[0:v]trim={p0}:{p1},setpts=PTS-STARTPTS[v{j}]"); fc.append(f"[0:a]atrim={p0}:{p1},asetpts=PTS-STARTPTS[a{j}]"); vl.append(f"[v{j}]"); al.append(f"[a{j}]")
    fc.append(f"{''.join(vl)}concat=n={len(parts)}:v=1:a=0,scale=1080:1920,{TM},fps=30{',hue=s=0' if k.get('hook') else ''}[vb]")  # hook abu-abu (V8)
    au=f"{''.join(al)}concat=n={len(parts)}:v=0:a=1"
    if 'beep' in k:
        b0,b1=rel(k['beep'][0]),rel(k['beep'][1])
        au+=f",volume=enable='between(t,{b0},{b1})':volume=0"
    fc.append(au+f",{AF}[as]")
    if 'beep' in k: fc.append(f"sine=f=1000:d={b1-b0+0.02},volume=0.25,adelay={int(b0*1000)}|{int(b0*1000)},aresample=48000,aformat=channel_layouts=stereo[bp];[as][bp]amix=inputs=2:normalize=0:duration=first[as2]")
    last='[vb]'; ins=['-i',src]
    for i,(s0,s1,t) in enumerate(k['subs']):
        ins+=['-i',f"{K}/s{f}{'h' if k.get('hook') else ''}_{i}.png"]; e0=rel(s0); e1=rel(s1) if i<len(k['subs'])-1 else dur+1
        fc.append(f"{last}[{i+1}:v]overlay=0:0:enable='gte(t,{e0:.3f})*lt(t,{e1:.3f})'[o{i}]"); last=f'[o{i}]'
    ff(*ins,'-filter_complex',';'.join(fc),'-map',last,'-map','[as2]' if 'beep' in k else '[as]','-t',f'{dur:.3f}','-c:v','libx264','-crf','17','-preset','fast','-c:a','aac','-b:a','192k','-ar','48000',f'{K}/seg{idx}a.mp4')
    if k.get('hook'):
        segs.append(f'seg{idx}a.mp4'); print('ok hook',f,round(dur,2),flush=True); continue
    # reaksi: zoom ke wajah + teks + sfx
    fx,fy=k['face']; N=int(PD*30)
    Z="if(lt(on,6),1+0.45*(1-pow(1-on/6,3)),1.45+0.02*(on-6)/24)"
    shk="if(lt(on,8),14*sin(on*2.7)*(1-on/8),0)"
    vf=(f"[0:v]trim={b}:{b+PD},setpts=PTS-STARTPTS,scale=1080:1920,{TM},fps=30,tpad=stop_mode=clone:stop_duration={PD},trim=0:{PD},"
        f"scale=2160:3840,zoompan=z='{Z}':x='{fx*2}*(1-1/zoom)+{shk}':y='{fy*2}*(1-1/zoom)+{shk}':d=1:s=1080x1920:fps=30[z];[z][1:v]overlay=0:0[v]")
    af=(f"[0:a]atrim={b}:{b+PD},asetpts=PTS-STARTPTS,{AF},volume=-12dB,apad,atrim=0:{PD}[o];"
        f"[2:a]atrim=0:{PD},afade=t=out:st={PD-0.25}:d=0.25,aresample=48000,aformat=channel_layouts=stereo,volume=-3dB[s];[o][s]amix=inputs=2:normalize=0:duration=first[a]")
    ff('-i',src,'-i',f'{K}/p{f}.png','-i',f"{SFX}/{k['sfx']}.mp3",'-filter_complex',vf+';'+af,'-map','[v]','-map','[a]','-t',str(PD),'-c:v','libx264','-crf','17','-preset','fast','-c:a','aac','-b:a','192k','-ar','48000',f'{K}/seg{idx}b.mp4')
    segs+= [f'seg{idx}a.mp4',f'seg{idx}b.mp4']; print('ok',f,round(dur,2),flush=True)
open(f'{K}/list.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
ff('-f','concat','-safe','0','-i',f'{K}/list.txt','-c','copy',f'{K}/isi.mp4')
ff('-sseof','-0.04','-i',f'{K}/isi.mp4','-update','1','-frames:v','1',f'{K}/akhir.png')
