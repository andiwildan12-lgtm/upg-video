import json,re,sys
txt=open('n19.txt').read()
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
W=merge(W,'seribu tujuh ratusan'.split(),'1700-an')
W=merge(W,'seribu delapan ratusan'.split(),'1800-an')
W=merge(W,'seribu delapan ratus lima belas'.split(),'1815')
W=merge(W,'seribu delapan ratus lima puluhan'.split(),'1850-an')
BOLD={'mana?','lain.','manusia.','gading.','dapat?','giginya,','meninggal.','perang.','1815,','dijual.','Waterloo.','porselen','murah.','ditinggalkan.','khusus,','sendiri.','aneh.'}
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
K=dict(dari=at('dari gigi orang'),fol=at('follow dalam'),era=at('di eropa'),asli=at('sering dipasangi'),gading=at('gigi itu dipasang'),masalah=at('masalahnya gigi'),jadi=at('jadi dari'),miskin=at('ada orang miskin'),mati=at('ada juga'),perang=at('bahkan di'),wat=at('setelah perang'),korban=at('puluhan ribu'),cabut=at('gigi mereka'),juluk=at('gigi palsu seperti'),por=at('akhir 1700an'),vul=at('sekitar 1850an'),tinggal=at('pelanpelan gigi'),now=at('sekarang gigi'),cetak=at('dicetak sesuai'),cta=at('kirim ke'))
K['card']=round(W[-1][1]+2.4,3);K['total']=round(K['card']+2.8,3)
json.dump(dict(K=K,subs=subs,words=W,blur=[]),open('cfg19.json','w'));print(K)
