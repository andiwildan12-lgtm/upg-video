import json,subprocess
K=json.load(open('cfg21.json'))['K'];DUR=K['total']
E=[]
def e(f,t,db,d=None):E.append((f,t,db,d))
W='whoosh';C='click'
e(C,0.2,-20);e(C,0.6,-22);e('pop',K['tinggal'],-18);e('pulse',K['dulu']+0.2,-21,1.2)
e('pop',K['fol'],-16);e(C,K['fol']+0.5,-19)
for k in ('tanpa','wells','morton','lokal','kok','pro','now'):e(W,K[k]-0.2,-21)
e('pop',K['tanpa']+0.6,-19);e('pop',K['minum'],-20);e('pop',K['pegang'],-20)
e('pop',K['wells']+0.3,-19);e('fizz',K['gas'],-22,1.4);e('pop',K['sendiri'],-20);e('shimmer',K['tidak'],-22)
e('pop',K['umum'],-19);e('pulse',K['teriak'],-19,1.4);e('crack',K['gagal']+0.3,-17)
e('pop',K['morton']+0.3,-19);e('fizz',K['eter'],-22,1.4);e('pop',K['tidur'],-20);e('shimmer',K['modern']+0.2,-20)
e('pop',K['lokal']+0.4,-20);e('shimmer',K['satu']+0.2,-21)
e('pop',K['kok']+0.3,-19);e('snap',K['candu']+0.4,-18)
e('pop',K['pro']+0.3,-19);e('pop',K['aman'],-20);e('pop',K['lido']+0.3,-19);e('shimmer',K['masih'],-21)
e('pop',K['now']+0.3,-20);e('pop',K['suntik'],-20);e('shimmer',K['nyaman'],-20)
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
