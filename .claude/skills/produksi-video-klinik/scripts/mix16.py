import json,subprocess
K=json.load(open('cfg16.json'))['K'];DUR=K['total']
E=[]
def e(f,t,db,d=None):E.append((f,t,db,d))
W='whoosh';C='click'
e('pop',0.15,-16);e('pulse',0.3,-24,1.6);e('pop',K['lebih'],-17);e('scaler',K['lebih']-0.3,-24,2.2);e('snap',K['tapi'],-18)
e('pop',K['fol'],-16);e(C,K['fol']+0.5,-19)
for k in ('meh','manik','alat','duga','coba','sebelas','beberapa','waktu','jawab','now'):e(W,K[k]-0.2,-21)
e('pop',K['meh']+0.2,-19);e(C,K['tongkat'],-19);e(C,K['tali'],-19);e('pop',K['duga']+0.3,-20)
e('scaler',K['coba']+0.3,-22,2.4);e('pop',K['coba']+0.3,-18)
for i in range(11):e(C,K['sebelas']+0.15+i*0.09,-25)
for i in range(4):e('pop',K['beberapa']+0.6+i*0.25,-21)
e('crack',K['waktu']+0.3,-18,0.9);e('pulse',K['selamat'],-20,1.8)
e('dive',K['jawab']-0.2,-22);e(C,K['pinggir']+0.6,-17);e('shimmer',K['artinya']+0.2,-19)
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
