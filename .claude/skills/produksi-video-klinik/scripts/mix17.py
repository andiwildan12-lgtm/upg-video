import json,subprocess
K=json.load(open('cfg17.json'))['K'];DUR=K['total']
E=[]
def e(f,t,db,d=None):E.append((f,t,db,d))
W='whoosh';C='click'
e('pop',0.15,-16);e('pulse',0.3,-24,1.6);e('pop',K['alat'],-16);e('scaler',K['alat']-0.2,-24,1.6);e('pop',K['nama'],-18);e('snap',K['ngilu']+0.6,-18)
e('pop',K['fol'],-16);e(C,K['fol']+0.5,-19)
for k in ('eropa','cakar','putar','masalah','patah','tang','now'):e(W,K[k]-0.2,-21)
e(C,K['cakar']+0.3,-19);e(C,K['kait']+0.4,-18);e(C,K['tumpu']+0.5,-19)
e('scaler',K['putar']+0.2,-21,2.6);e('crack',K['cungkil']+0.3,-19,0.9);e('pulse',K['bius'],-19,1.8)
e('dive',K['jadi']-0.2,-21)
e('crack',K['patah']+0.15,-17,0.9);e('snap',K['gusi']+0.2,-19);e('crack',K['rahang']+0.4,-16,0.9)
e('shimmer',K['tang']+0.3,-20);e('pop',K['tinggal']+0.3,-20)
e('shimmer',K['now']+0.3,-20)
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
