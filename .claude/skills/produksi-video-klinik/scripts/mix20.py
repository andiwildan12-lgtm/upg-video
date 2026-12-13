import json,subprocess
K=json.load(open('cfg20.json'))['K'];DUR=K['total']
E=[]
def e(f,t,db,d=None):E.append((f,t,db,d))
W='whoosh';C='click'
e(C,0.2,-20);e(C,0.6,-22);e(C,1.0,-22);e('pop',K['jawab'],-18);e('pop',K['kapan'],-16)
e('pop',K['fol'],-16);e(C,K['fol']+0.5,-19)
for k in ('email','atap','masalah','jadi'):e(W,K[k]-0.2,-21)
e('pop',K['nosaraf']+0.3,-19);e('pop',K['tambal1']+0.4,-19);e('shimmer',K['tambal1']+0.6,-21)
e('pop',K['dentin']+0.4,-19);e('pop',K['saluran']+0.3,-19);e('fizz',K['ngilu'],-22,1.4);e('pop',K['dingin'],-20)
e('pulse',K['saraf']+0.8,-20,1.6);e('pop',K['cukup'],-18)
e('pop',K['dempul'],-19);e('shimmer',K['dempul']+0.8,-22);e('dive',K['rembes']+0.3,-24,1.2);e('crack',K['bongkar']+0.2,-18)
e('pop',K['masalah']+0.5,-20);e('pulse',K['padahal'],-19,1.6);e('pop',K['padahal']+0.4,-18)
e('pop',K['jadi']+0.4,-19);e('pop',K['ketahuan']+0.3,-19);e('shimmer',K['ketahuan']+0.6,-20);e('pop',K['kalau']+0.3,-19)
e(W,K['ingat']-0.1,-22);e('pop',K['bukan'],-17)
e(W,K['cta'],-21);e('pop',K['cta']+0.5,-17)
e('pop',K['card'],-18);e('shimmer',K['card']+0.1,-15)
ins=['-i','take_pad.wav','-f','lavfi','-i',f'anoisesrc=color=brown:amplitude=0.6:d={DUR},lowpass=f=420,highpass=f=60,volume=0.035']
fl=['[0:a]adelay=300|300,loudnorm=I=-16:TP=-1.5:LRA=7,apad=whole_dur=%s[v]'%DUR,'[1:a]afade=t=in:d=0.6,afade=t=out:st=%s:d=0.5[amb]'%(DUR-0.5)]
lab=['[v]','[amb]']
for i,(f,t,db,d) in enumerate(E):
    ins+=['-i',f'sfx/sfx_{f}.mp3'];j=i+2;ms=int(max(0,t)*1000)
    tr=f'atrim=0:{d},afade=t=out:st={max(0,d-0.4)}:d={min(0.4,d)},' if d else ''
    fl.append(f'[{j}:a]{tr}aformat=channel_layouts=stereo,volume={db}dB,adelay={ms}|{ms}[s{i}]');lab.append(f'[s{i}]')
fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0:duration=first,alimiter=limit=0.8:level=disabled,atrim=0:{DUR}[out]')
subprocess.run(['ffmpeg','-y','-v','error']+ins+['-filter_complex',';'.join(fl),'-map','[out]','-ar','48000','-ac','2','track.wav'],check=True);print(len(E),'events')
