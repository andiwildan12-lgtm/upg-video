import json,subprocess
K=json.load(open('cfg.json'))['K'];DUR=K['total']
E=[]
def e(f,t,db,d=None):E.append((f,t,db,d))
W='whoosh';C='click'
e('pop',0.4,-17);e(W,0.6,-22);e('snap',K['faktanya']+0.05,-14);e('crack',K['faktanya']+0.1,-20)
e(W,K['sesuatu']-0.1,-21);e('pop',K['sesuatu']+0.1,-18)
e('pop',K['fol1'],-15);e(C,K['fol1']+0.5,-19)
e(W,K['cerita']-0.1,-20);e('pop',K['cerita']+0.2,-19);e('scaler',K['cerita']+2.2,-26)
e(C,K['kasar'],-18);e('pulse',K['kasar']+1.0,-21);e('whoosh',K['kasar']+2.2,-24)
e(W,K['kenapa']-0.1,-21);e('crack',K['semen']-0.2,-17);e('shimmer',K['semen']+0.2,-19)
e(W,K['jadipas']-0.1,-20);e('scaler',K['jadipas']+0.2,-20);e('pop',K['jadipas']+1.0,-19);e('pop',K['jadipas']+2.0,-18)
e(W,K['disalahkan']-0.1,-20);e('snap',K['disalahkan']+0.95,-14)
e(W,K['pagar']-0.1,-20);e('fizz',K['lumpur']+0.2,-21);e('crack',K['lumpur']+0.8,-21)
e(W,K['tunda']-0.1,-21)
for i in range(3):e('pop',K['tunda']+0.8+i*0.5,-19)
e(W,K['jadi']-0.1,-21);e('snap',K['jadi']+0.5,-18);e('snap',K['sikat'],-18);e('snap',K['benang'],-18)
e(W,K['ingat']-0.1,-21);e('shimmer',K['ingat']+1.2,-20);e('snap',K['ingat']+2.6,-14)
e(W,K['cta'],-21);e('pop',K['cta']+0.3,-17)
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
