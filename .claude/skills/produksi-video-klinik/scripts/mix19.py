import json,subprocess
K=json.load(open('cfg19.json'))['K'];DUR=K['total']
E=[]
def e(f,t,db,d=None):E.append((f,t,db,d))
W='whoosh';C='click'
e('pop',0.15,-16);e('pulse',0.3,-24,1.6);e('pop',K['dari'],-16);e('shimmer',K['dari']+1.4,-22)
e('pop',K['fol'],-16);e(C,K['fol']+0.5,-19)
for k in ('era','gading','masalah','miskin','wat','por','now'):e(W,K[k]-0.2,-21)
e('book',K['era']+0.1,-22);e('pop',K['asli']+0.3,-19);e(C,K['gading']+0.6,-19)
e('pop',K['masalah']+0.4,-19);e('pulse',K['jadi'],-20,1.6);e('pop',K['jadi'],-17)
e('pop',K['miskin'],-18);e('pop',K['mati'],-18);e('pop',K['perang'],-18)
e('pop',K['wat']+0.3,-18);e('pop',K['korban']+0.2,-20);e('snap',K['cabut'],-19);e('pop',K['cabut']+0.3,-19);e('shimmer',K['juluk'],-21)
e('pop',K['por']+0.8,-19);e('shimmer',K['por']+0.9,-21);e('pop',K['vul']+0.6,-19);e('whoosh',K['tinggal'],-23)
e('pop',K['now']+0.4,-19);e('pop',K['cetak']+0.3,-19);e('shimmer',K['cetak']+1,-20)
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
