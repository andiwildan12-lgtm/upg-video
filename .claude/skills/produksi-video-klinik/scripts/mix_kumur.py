import json,subprocess
K=json.load(open('cfg.json'))['K'];DUR=K['total']
E=[]
def e(f,t,db,d=None):E.append((f,t,db,d))
W='whoosh';C='click'
e('pop',0.2,-16);e('fizz',0.5,-19);e('fizz',2.0,-22)
e('pop',K['fol1'],-15);e(C,K['fol1']+0.5,-19)
e(C,K['t1'],-17);e('shimmer',K['t1']+0.5,-21)
e(W,K['t2']-0.5,-20);e('dive',K['t2']-0.5,-22)
for i in range(4):e('pop',K['t2']+0.3+i*0.12,-25)
e('shimmer',K['t2']+2.6,-20)
e(C,K['t3'],-17);e('fizz',K['t3']+0.6,-19)
e(W,K['tembok']-0.15,-20);e('fizz',K['tembok']+1.8,-20);e('snap',K['tembok']+2.4,-22)
e(W,K['masalah']-0.15,-21)
for i in range(4):e('fizz',K['masalah']+0.3+i*0.7,-24)
e('pop',K['obat']-0.1,-18)
e(W,K['kabar']-0.1,-21);e('shimmer',K['kabar']+0.2,-19)
e(C,K['cara1'],-17);e('pop',K['cara1']+0.7,-20)
e(C,K['cara2'],-17);e('fizz',K['cara2']+0.5,-25)
e(C,K['cara3'],-17);e('pop',K['cara3']+0.3,-19)
e(W,K['ingat']-0.1,-22);e('shimmer',K['ingat']+0.3,-20)
e(W,K['cta'],-21);e('pop',K['cta']+0.5,-17)
for i in range(3):e('pop',K['cta']+0.8+i*0.3,-17)
e('pop',K['follow'],-14);e(C,K['follow']+0.5,-18)
e('pop',K['card'],-18);e('shimmer',K['card']+0.1,-15)
ins=['-i','take.mp3','-f','lavfi','-i',f'anoisesrc=color=brown:amplitude=0.6:d={DUR},lowpass=f=420,highpass=f=60,volume=0.035']
fl=['[0:a]adelay=300|300,loudnorm=I=-16:TP=-1.5:LRA=7,apad=whole_dur=%s[v]'%DUR,'[1:a]afade=t=in:d=0.6,afade=t=out:st=%s:d=0.5[amb]'%(DUR-0.5)]
lab=['[v]','[amb]']
for i,(f,t,db,d) in enumerate(E):
    ins+=['-i',f'sfx/sfx_{f}.mp3'];j=i+2;ms=int(max(0,t)*1000)
    tr=f'atrim=0:{d},afade=t=out:st={d-0.4}:d=0.4,' if d else ''
    fl.append(f'[{j}:a]{tr}aformat=channel_layouts=stereo,volume={db}dB,adelay={ms}|{ms}[s{i}]');lab.append(f'[s{i}]')
fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0:duration=first,alimiter=limit=0.89,atrim=0:{DUR}[out]')
subprocess.run(['ffmpeg','-y','-v','error']+ins+['-filter_complex',';'.join(fl),'-map','[out]','-ar','48000','-ac','2','track.wav'],check=True);print(len(E),'events')
