import json,re,sys
txt=open('n21-bius.txt').read()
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
W=merge(W,'seribu delapan ratus empat puluh empat'.split(),'1844')
W=merge(W,'seribu delapan ratus delapan puluh empat'.split(),'1884')
W=merge(W,'seribu sembilan ratus empat puluh delapan'.split(),'1948')
W=merge(W,'seribu sembilan ratusan'.split(),'1900-an')
BOLD={'segampang','ditahan.','dipegangi','tertawa.','berteriak.','gagal.','eter','tertidur,','modern.','satu','kokain','kecanduan.','procaine,','aman.','lidocaine','gel','nyaman'}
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
K=dict(tinggal=at('tinggal disuntik'),dulu=at('dulu nggak'),fol=at('follow dalam'),tanpa=at('sebelum ada'),minum=at('pasien minum'),pegang=at('lalu dipegangi'),
 wells=at('tahun 1844'),gas=at('mencoba gas tertawa'),sendiri=at('giginya sendiri'),tidak=at('dan katanya'),umum=at('tapi waktu'),teriak=at('pasiennya berteriak'),gagal=at('wells dianggap'),
 morton=at('dua tahun'),eter=at('gas eter'),tidur=at('pasien tertidur'),modern=at('hari itu'),lokal=at('tapi gas'),satu=at('untuk urusan'),
 kok=at('tahun 1884'),candu=at('ampuh tapi'),pro=at('awal 1900an'),aman=at('bius suntik'),lido=at('lalu tahun'),cepat=at('kerjanya lebih'),masih=at('dan sampai'),
 now=at('sekarang gusi'),suntik=at('baru disuntik'),nyaman=at('jauh lebih'),cta=at('kirim ke'))
K['card']=round(W[-1][1]+2.4,3);K['total']=round(K['card']+2.8,3)
json.dump(dict(K=K,subs=subs,words=W,blur=[]),open('cfg21.json','w'));print(K)
