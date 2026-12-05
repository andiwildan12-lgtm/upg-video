import json,subprocess
K=json.load(open('cfg15.json'))['K'];DUR=K['total']
E=[]
def e(f,t,db,d=None):E.append((f,t,db,d))
W='whoosh';C='click'
e('pop',0.15,-16);e('pulse',0.3,-24,1.6);e('snap',K['untung']+0.1,-18)
e('pop',K['fol'],-16);e(C,K['fol']+0.5,-19)
Z=[K['bor']-0.2,K['tanpa']-0.3,K['asli']-0.3,K['sejak']-0.3,K['rontgen']-0.7]
for k in ('e1','e2','e3','e4','e5'):e(W,K[k]-0.2,-20)
for z in Z:e('dive',z-0.5,-23)
e('scaler',K['e1']+0.6,-27,2.2);e('scaler',Z[0]+0.2,-22,1.6)
e('fizz',K['pasar'],-24);e('crack',K['tanpa']+0.9,-16,0.9);e('pop',K['tonton'],-20)
e(C,K['asli']+0.4,-17);e('pop',K['tentara']+0.2,-19)
e('fizz',K['e4']+0.6,-22,2.5);e('fizz',Z[3]+0.2,-24,2.0);e('shimmer',K['sejak']+0.4,-21)
e('shimmer',K['rontgen']-0.5,-19);e(C,K['tambal']+0.6,-16);e('shimmer',K['tambal']+0.7,-18)
for i in range(5):e(C,K['takut']+0.4+i*0.45,-22)
e('pop',K['ganti']+0.1,-16)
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
