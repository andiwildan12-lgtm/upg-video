import json,subprocess
K=json.load(open('cfg_b.json'))['K'];DUR=K['total']
E=[]
def e(f,t,db,d=None):E.append((f,t,db,d))
W='whoosh';C='click'
e('pop',0.2,-16);e('snap',K['bukan']+0.15,-17)
e('pop',K['fol'],-15);e(C,K['fol']+0.5,-19)
e(W,K['malam']-0.2,-21);e('pulse',K['malam']+0.3,-26,2.0)
# gesekan gigi: krek pelan berulang saat menggertak
t=K['gigi']+0.3
while t<K['pagi']-0.4:e('crack',t,-27,0.5);t+=1.25
e(W,K['pagi']-0.2,-21);e(C,K['pagi']+0.6,-19);e(C,K['pagi']+1.2,-19)
e(W,K['ganti']+0.2,-20);e('pop',K['ganti']+0.9,-18)
e('fizz',K['besok']+0.2,-22)
e(W,K['bulan']-0.2,-21);e('scaler',K['bulan']+0.8,-27,1.2)
e('shimmer',K['dingin']+0.2,-22)
e('crack',K['retak']+0.2,-17,0.9)
e(W,K['tahu']-0.2,-21)
for i in range(3):e('crack',K['krek']+0.1+i*0.6,-22,0.5)
e('pop',K['krek']+0.6,-17)
e(W,K['periksa']-0.2,-21);e('shimmer',K['pelindung']+0.3,-18)
e('snap',K['bantal']+0.15,-17)
e(W,K['lembur']-0.2,-21);e('crack',K['lembur']+0.5,-26,0.5);e('crack',K['lembur']+1.3,-26,0.5)
e(W,K['cta'],-21);e('pop',K['cta']+0.5,-17)
e('pop',K['card'],-18);e('shimmer',K['card']+0.1,-15)
ins=['-i','take_raw.mp3','-f','lavfi','-i',f'anoisesrc=color=brown:amplitude=0.6:d={DUR},lowpass=f=420,highpass=f=60,volume=0.035']
fl=['[0:a]adelay=300|300,loudnorm=I=-16:TP=-1.5:LRA=7,apad=whole_dur=%s[v]'%DUR,'[1:a]afade=t=in:d=0.6,afade=t=out:st=%s:d=0.5[amb]'%(DUR-0.5)]
lab=['[v]','[amb]']
for i,(f,t,db,d) in enumerate(E):
    ins+=['-i',f'sfx/sfx_{f}.mp3'];j=i+2;ms=int(max(0,t)*1000)
    tr=f'atrim=0:{d},afade=t=out:st={d-0.4 if d>0.4 else 0}:d={min(0.4,d)},' if d else ''
    fl.append(f'[{j}:a]{tr}aformat=channel_layouts=stereo,volume={db}dB,adelay={ms}|{ms}[s{i}]');lab.append(f'[s{i}]')
fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0:duration=first,alimiter=limit=0.89,atrim=0:{DUR}[out]')
subprocess.run(['ffmpeg','-y','-v','error']+ins+['-filter_complex',';'.join(fl),'-map','[out]','-ar','48000','-ac','2','track.wav'],check=True);print(len(E),'events')
