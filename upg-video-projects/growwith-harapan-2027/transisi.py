# Transisi hook Tari -> Dwi: geser ke kiri dengan pantulan (easeOutBack), 0,35 dtk (V10, permintaan Dwi)
import subprocess
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
H=dur('kerja/b/seg0a.mp4'); D=0.35
q="(1-P)"; e=f"(1+2.70158*pow({q}-1,3)+1.70158*pow({q}-1,2))"
sx=f"(X+W*{e})"
pl=lambda n: f"if(lt({sx},W),a{n}({sx},Y),b{n}(clip({sx}-W,0,W-1),Y))"
expr=f"if(eq(PLANE,0),{pl(0)},if(eq(PLANE,1),{pl(1)},{pl(2)}))"
fc=(f"[0:v]trim=0:{H},setpts=PTS-STARTPTS,format=gbrp[a];[0:v]trim=start={H},setpts=PTS-STARTPTS,format=gbrp[b];"
    f"[a][b]xfade=transition=custom:duration={D}:offset={H-D}:expr='{expr}',format=yuv420p[v];"
    f"[0:a]atrim=0:{H},asetpts=PTS-STARTPTS[aa];[0:a]atrim=start={H},asetpts=PTS-STARTPTS[ab];[aa][ab]acrossfade=d={D}[au]")
subprocess.run(['ffmpeg','-v','error','-y','-i','kerja/b/isi.mp4','-filter_complex',fc,'-map','[v]','-map','[au]','-c:v','libx264','-crf','16','-preset','fast','-c:a','aac','-b:a','192k','kerja/b/isi2.mp4'],check=True)
print('ok',H,dur('kerja/b/isi2.mp4'))
