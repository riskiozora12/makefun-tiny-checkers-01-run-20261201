import os,json,urllib.request as u
ST=[];JM=[]
def z(r,f):return r*4+f//2 if 0<=r<8>0<=f<8 else-1
for q in range(32):
 a=q>>2;b=(q&3)*2|a&1
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r=a+dr;f=b+df;ST.append(z(r,f))
  r+=dr;f+=df;JM.append(z(r,f))
NM=[chr(97+((q&3)*2|q>>2&1))+str(q//4+1)for q in range(32)]
PM=b'/848000/155247736::7;>>:?@@@000/'
PK=b'*03-063-06936<9339<63960-360-30*'
B=W=K=S=Q=N=0
LIM=16000;F=2**32-1;C=1<<42;L=int.bit_length;DR=((0,1),(2,3),(0,3))
TT={};KL=[[-1]*2 for _ in range(70)];HI=[0]*1024;SK=[]
AB=Exception
def jp(st,q,kg,oc,th,tk,mv):
 a,z=DR[2 if kg else S];y=0
 for d in range(a,z+1):
  l=JM[q*4+d];i=ST[q*4+d]
  if l>=0 and not oc>>l&1 and th>>i&1:
   y=1;t=tk|1<<i
   if not kg and(l<4 if S else l>27):mv.append(st|l<<5|t<<10|C)
   else:jp(st,l,kg,oc^1<<i,th^1<<i,t,mv)
 if not y and tk:mv.append(st|q<<5|tk<<10)
def gen():
 us=(B,W)[S];th=(W,B)[S];oc=B|W;mv=[];qv=[];p=us
 while p:
  q=L(b:=p&-p)-1;p^=b;jp(q,q,K&b,oc^b,th,0,mv)
  if not mv:
   kg=K&b;a,z=DR[2 if kg else S]
   for d in range(a,z+1):
    t=ST[q*4+d]
    if t>=0 and not oc>>t&1:qv.append(q|t<<5|C*(not kg and(t<4 if S else t>27)))
 return mv or qv
def ev():
 s=0;m=B|W
 while m:
  q=L(b:=m&-m)-1;m^=b
  if B&b:s+=102+PK[q] if K&b else 52+PM[q]
  else:s-=102+PK[31-q] if K&b else 52+PM[31-q]
 a=B.bit_count();b=W.bit_count();k=(B&K).bit_count()-(W&K).bit_count()
 s+=(a-b+k*2)*(24-a-b)
 return(s,-s)[S]+5
def mk(m):
 global B,W,K,S,Q
 SK.append((B,W,K,S,Q))
 f=m&31;t=m>>5&31;c=m>>10&F
 K&=~c;g=1<<f;h=1<<t
 if S:B&=~c;W=W^g|h
 else:W&=~c;B=B^g|h
 if K&g:K=K^g|h
 elif m&C:K|=h
 Q=0 if c else Q+1;S^=1
def um():
 global B,W,K,S,Q
 B,W,K,S,Q=SK.pop()
def kf(m):
 c=m>>10&F
 if m==TM:return 1<<30
 if c:return(1<<29)+c.bit_count()*8+(m&C>0)
 if m&C:return 1<<28
 k=KL[PL]
 if m in k:return(1<<27)+(m==k[0])
 return HI[m&1023]
def srch(dp,al,be,pl):
 global N,TM,PL
 N+=1
 if N>LIM:raise AB
 if Q>=40:return 0
 mv=gen()
 if not mv:return pl-1e5
 cp=mv[0]>>10&F
 if dp<=0 and not cp:return ev()+len(mv)*3
 ky=B|W<<32|K<<64|S<<96|Q<<97
 e=TT.get(ky);tm=-1
 if e:
  tm=e[3]
  if e[0]>=dp:
   s=e[1];s+=-pl if s>9e4 else pl if s<-9e4 else 0
   if e[2]==0 or e[2]==2 and s>=be or e[2]==1 and s<=al:return s
 TM=tm;PL=pl
 mv.sort(key=kf,reverse=1)
 a0=al;bs=-1e5-1;bm=mv[0]
 for i,m in enumerate(mv):
  mk(m)
  try:
   s=-srch(dp-1,-al-1,-al,pl+1)if i else-srch(dp-1,-be,-al,pl+1)
   if i and s>al:s=-srch(dp-1,-be,-al,pl+1)
  finally:um()
  if s>bs:bs=s;bm=m
  if s>al:al=s
  if al>=be:
   if not m>>10&F and not m&C:
    k=KL[pl];k[1]=k[0];k[0]=m
    HI[m&1023]+=dp*dp
   break
 TT[ky]=(dp,bs+(pl if bs>9e4 else-pl if bs<-9e4 else 0),2*(bs>=be)+(bs<=a0),bm)
 return bs
def root():
 global N,TM,PL,LIM
 N=0
 LIM=24000 if(B|W).bit_count()<12 else 16000
 mv=gen()
 if len(mv)==1:return mv[0]
 TM=-1;PL=0;mv.sort(key=kf,reverse=True)
 bm=mv[0]
 for d in range(25):
  try:
   al=-1e5-1;sc={}
   for j,m in enumerate(mv):
    mk(m)
    try:
     if j:s=-srch(d-1,-al-1,-al,1)
     else:s=-srch(d-1,-1e5-1,-al,1)
     if j and s>al:s=-srch(d-1,-1e5-1,-al,1)
    finally:um()
    sc[m]=s
    if s>al:al=s
   mv.sort(key=sc.get,reverse=1)
   bm=mv[0];bs=sc[bm]
   if bs>9e4:break
  except AB:break
 return bm
def pth(m):
 f=m&31;t=m>>5&31;c=m>>10&F
 if not c:return NM[f]+NM[t]
 return w(f,c,(B|W)^(1<<f),NM[f],t)
def w(q,r,o,pa,t):
 if q==t and not r:return pa
 for d in range(4):
  l=JM[q*4+d];i=ST[q*4+d]
  if l>=0 and not o>>l&1 and r>>i&1:
   x=w(l,r^1<<i,o^1<<i,pa+NM[l],t)
   if x:return x
def post(p,o):
 try:return json.load(u.urlopen(U+p,json.dumps(o).encode()))
 except:return{'error':1}
U=os.environ['MAKEFUN_ENV_URL']
while(g:=post('/game',{})).get('status')!='done':
 while g.get('status')=='your_move':
  b=g['position'].split();B=0;W=0;K=0
  for i,ch in enumerate(b[0]):
   v=1<<i
   B|=v*(ch in'bB');W|=v*(ch in'wW');K|=v*(ch in'BW')
  S=b[1]=='w';Q=int(b[2])
  mv=g['legal_moves']
  tx=mv[0] if len(mv)==1 else pth(root())
  h=post('/move',{'game':g['game'],'move':tx})
  if 'error' in h:h=post('/move',{'game':g['game'],'move':mv[0]})
  g=h if 'error' not in h else post('/game',{})
