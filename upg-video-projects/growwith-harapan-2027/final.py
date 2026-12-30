"""Gabung isi + penutup, musik pelan di bawah suara, pop di penutup, loudnorm -14 LUFS."""
import subprocess
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
dur=lambda f: float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
H=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','kerja/b/seg0a.mp4']))  # durasi hook Tari
I='kerja/b/isi.mp4'; C='kerja/b/cta.mp4'; d=dur(I); T=d+3.8
M='../edukasi-cabut-firdha/public/backsound.mp3'; P='../ainun-tusuk-gigi/public/sfx/pop.mp3'
W=f"0.85*exp(-pow((T-{H:.3f})/0.06,2))"  # kurva kilatan, puncak tepat di potongan hook -> Dwi (V9)
fc=(f"[0:v]format=gbrp,split[va][vb];[vb]gblur=sigma=28[vg];[va][vg]blend=all_expr='A*(1-{W})+(255-(255-A)*(255-B)/255)*{W}',format=yuv420p[vf];"
    f"[vf]eq=brightness='0.3*exp(-pow((t-{H:.3f})/0.06,2))':contrast='1-0.2*exp(-pow((t-{H:.3f})/0.06,2))':eval=frame[vx];"
    f"[vx][1:v]concat=n=2:v=1:a=0[v];[0:a]apad,atrim=0:{T}[sp];"
    f"[2:a]atrim=0:{d},afade=t=in:d=0.3,afade=t=out:st={d-0.6}:d=0.6,volume=-27dB,aresample=48000,aformat=channel_layouts=stereo[m];"
    f"[3:a]asplit=2[p1][p2];[p1]volume=-4dB,adelay={int((d+0.1)*1000)}|{int((d+0.1)*1000)}[q1];[p2]volume=-9dB,adelay={int((d+1.75)*1000)}|{int((d+1.75)*1000)}[q2];"
    f"[4:a]volume=-5dB,adelay={int((H-0.35)*1000)}|{int((H-0.35)*1000)},aresample=48000,aformat=channel_layouts=stereo[t1];"
    f"[5:a]volume=-9dB,adelay={int(H*1000)}|{int(H*1000)},aresample=48000,aformat=channel_layouts=stereo[t2];"
    f"[sp][m][q1][q2][t1][t2]amix=inputs=6:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
ff('-i',I,'-i',C,'-i',M,'-i',P,'-i','../ainun-tusuk-gigi/public/sfx/whoosh.mp3','-i','../ainun-tusuk-gigi/public/sfx/sparkle.mp3','-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','18','-preset','slow','-profile:v','high','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','out/growwith-harapan-2027-V1.mp4')
