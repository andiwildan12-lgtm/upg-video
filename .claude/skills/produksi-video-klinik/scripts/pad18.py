import json,numpy as np,wave
def rd(p):
  w=wave.open(p);sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.0;return x,sr
def wr(p,x,sr):
  w=wave.open(p,'w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes())
d=json.load(open('/dev/stdin'))
W=[w for w in d['words'] if w['type']=='word' and not w['text'].startswith('[')]
json.dump({'words':W},open('words_raw.json','w'))
a,sr=rd('take_raw.wav')
# pause after word text -> extra seconds
P={'apa?':0.2,'habis.':0.15,'dalam.':0.15,'gigi.':0.0,'keluar.':0.2,'cacingnya.':0.3,'ada?':0.7,'cacing.':0.15,'gula.':0.25,'ketemu.':0.3,'bakteri.':0.2,'dicegah.':0.15,'rutin.':0.2}
cuts=[]
for i,w in enumerate(W[:-1]):
  if w['text'] in P:
    s,e=int(w['end']*sr),int(W[i+1]['start']*sr)
    if e<=s+480: c=(s+e)//2
    else:
      win=480;best=None
      for k in range(s,e-win,48):
        r=np.sqrt(np.mean(a[k:k+win]**2))
        if best is None or r<best[0]:best=(r,k+win//2)
      c=best[1]
    cuts.append((c,P[w['text']],i))
out=[];prev=0;f=int(0.006*sr);shift=[0]*len(W);acc=0
for c,p,i in cuts:
  seg=a[prev:c].copy();seg[-f:]*=np.linspace(1,0,f)
  if prev: seg[:f]*=np.linspace(0,1,f)
  out+= [seg,np.zeros(int(p*sr))];prev=c;acc+=p
  for j in range(i+1,len(W)):shift[j]=acc
seg=a[prev:].copy();seg[:f]*=np.linspace(0,1,f);out.append(seg)
wr('take_pad.wav',np.concatenate(out),sr)
W2=[dict(w,start=round(w['start']+shift[j],3),end=round(w['end']+shift[j],3)) for j,w in enumerate(W)]
json.dump({'words':W2},open('words_pad.json','w'))
print(len(W2),W2[-1]['end'],acc)
