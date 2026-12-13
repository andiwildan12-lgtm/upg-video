import json,re,sys
txt=open('n20.txt').read()
if len(sys.argv)>1:
  W=[[round(w['start']+0.3,3),round(w['end']+0.3,3),w['text']] for w in json.load(open(sys.argv[1]))['words'] if w['type']=='word']
else:
  t=0.3;W=[]
  for line in txt.split('\n'):
    for w in line.split():
      d=(0.30+0.032*len(w))*0.72;W.append([round(t,3),round(t+d-0.05,3),w]);t+=d
      if w[-1] in ',':t+=0.13
      if w[-1] in '.?:':t+=0.29
def merge(W,seq,rep):
  n=len(seq);i=0;out=[]
  while i<len(W):
    if [w[2].lower().strip(',.') for w in W[i:i+n]]==seq:
      last=W[i+n-1][2];p=last[-1] if last[-1] in ',.' else ''
      out.append([W[i][0],W[i+n-1][1],rep+p]);i+=n
    else:out.append(W[i]);i+=1
  return out
BOLD={'datang.','email.','saraf,','dentin.','ngilu','saraf.','didempul.','bongkar.','sakit','rutin,','ditunggu.','nundanya.','takut','sakit.'}
subs=[];cur=[]
for i,w in enumerate(W):
  cur.append(w);t=w[2]
  if t[-1] in '.?:' or (t[-1]==',' and len(cur)>=4) or len(cur)>=7 or i==len(W)-1:
    subs.append([cur[0][0],cur[-1][1],' '.join(('<b>%s</b>'%x[2]) if x[2] in BOLD else x[2] for x in cur)]);cur=[]
def at(ph,n=0):
  toks=ph.split();c=0
  for i in range(len(W)):
    if [re.sub(r'[^\w]','',w[2]).lower() for w in W[i:i+len(toks)]]==toks:
      if c==n:return W[i][0]
      c+=1
  raise Exception(ph)
K=dict(jawab=at('jawabannya tergantung'),kapan=at('kapan kamu'),fol=at('follow dalam'),email=at('ceritanya begini'),luar=at('lapisan paling'),nosaraf=at('email nggak punya'),tambal1=at('kalau masih'),
 dentin=at('dibiarkan lubang masuk'),saluran=at('dentin punya'),ngilu=at('mulai ngilu'),dingin=at('minum dingin'),
 saraf=at('dibiarkan lagi'),cukup=at('di titik'),atap=at('mirip atap'),dempul=at('noda kecil'),rembes=at('dibiarkan airnya'),bongkar=at('harus bongkar'),
 masalah=at('masalahnya banyak'),padahal=at('padahal waktu'),jadi=at('jadi periksa'),ketahuan=at('karena lubang'),kalau=at('kalau gigi mulai'),ingat=at('ingat yang'),bukan=at('bukan tambalannya'),cta=at('kirim ke'))
K['card']=round(W[-1][1]+2.4,3);K['total']=round(K['card']+2.8,3)
json.dump(dict(K=K,subs=subs,words=W,blur=[]),open('cfg20.json','w'));print(K)
