# Tiny checkers engine (MIT): bitboard PVS, node-limited, Texel-tuned eval
import json,os,urllib.request as U
EU=os.environ['MAKEFUN_ENV_URL']
def Q(p,b):
 for _ in range(9):
  try:return json.load(U.urlopen(U.Request(EU+p,json.dumps(b).encode(),{'content-type':'application/json'})))
  except U.HTTPError:return 0
  except Exception:pass
I=[i+((i>>2)+1>>1)for i in range(32)]
V=sum(1<<x for x in I);NM={};R=[0]*8
for i in range(32):r=i>>2;NM[1<<I[i]]='abcdefgh'[i%4*2+r%2]+str(r+1);R[r]|=1<<I[i]
C=R[7],R[0];D=(4,5),(-4,-5);A=4,5,-4,-5
def J(f,x,O,E,k,c,p,L,s):
 e=1
 for d in A if k else D[s]:
  if d>0:m=x<<d;t=m<<d
  else:m=x>>-d;t=m>>-d
  if m&O and t&E:
   e=0;q=p+[t]
   if not k and t&C[s]:L.append((f,t,c|m,q))
   else:J(f,t,O^m,E|m,k,c|m,q,L,s)
 if e and c:L.append((f,x,c,p))
def G(P,O,K,s):
 E=V&~(P|O);L=[];u,w=(P,P&K)if s<1 else(P&K,P)
 X=u&(O>>4)&(E>>8)|u&(O>>5)&(E>>10)|w&(O<<4)&(E<<8)|w&(O<<5)&(E<<10)
 while X:f=X&-X;X^=f;J(f,f,O,E|f,f&K,0,[f],L,s)
 if L:return L
 for d in 4,5:
  m=u&E>>d
  while m:f=m&-m;m^=f;L.append((f,f<<d,0,0))
  m=w&E<<d
  while m:f=m&-m;m^=f;L.append((f,f>>d,0,0))
 return L
def MK(P,O,K,s,v):
 f,t,c,_=v;k=K&~c
 if K&f:k=k&~f|t
 elif t&C[s]:k|=t
 return O&~c,P&~f|t,k
W="T`khUa^VRP]SGNHHNC7D?=BI1NLI2222.5+-/16452/2<48<5<@:AG@6@GFB2222-?A]?DNVCNHK@JGGEGJCHHJ>KKGJIJJE"
def T(o,s):
 v=[0]*36
 for i in range(32):v[35-I[i]if s else I[i]]=(ord(W[o+i])-50)*4
 return[sum(v[c*9+j]for j in range(9)if x>>j&1)for c in range(4)for x in range(512)]
TO,TE,TK=[[T(o,s)for s in(0,1)]for o in(0,32,64)]
MT=[[[(a*n+b*(24-n))//24 for a,b in zip(TO[s],TE[s])]for s in(0,1)]for n in range(25)]
def S(t,x):return t[x&511]+t[512+(x>>9&511)]+t[1024+(x>>18&511)]+t[1536+(x>>27)]
def M(P,O,K,s):
 E=V&~(P|O);u,w=(P,P&K)if s<1 else(P&K,P)
 return(u&E>>4).bit_count()+(u&E>>5).bit_count()+(w&E<<4).bit_count()+(w&E<<5).bit_count()
def EV(P,O,K,s):
 n=(P|O).bit_count();m=MT[n];t=1-s
 return S(m[s],P&~K)-S(m[t],O&~K)+S(TK[s],P&K)-S(TK[t],O&K)+(P.bit_count()-O.bit_count())*(24-n)*137//24+8*(M(P,O,K,s)-M(O,P,K,t))
X=10**5
class Ab(Exception):pass
def SR(P,O,K,s,q,d,a,b,y):
 global N
 N+=1
 if N>LM:raise Ab
 if q>39:return 0
 L=G(P,O,K,s)
 if not L:return y-X
 c=L[0][2]
 if d<1 and not c:return EV(P,O,K,s)
 z=(P,O,K,s,q>20 and q);e=TT.get(z);h=0
 if e:
  g,f,v,h=e
  if g>=d and(f==0 or f==1 and v>=b or f==2 and v<=a):return v
 if L[1:]:
  k=KL.get(y,())
  L.sort(key=lambda m:(m[:3]==h)*1e9+m[2].bit_count()*1e6+(m[:2]in k)*1e5+H.get(m[:2],0),reverse=True)
 a0=a;B=-X-1;bm=L[0][:3]
 for i,m in enumerate(L):
  p,o,k=MK(P,O,K,s,m);n=0 if m[2]else q+1
  if i<1:v=-SR(p,o,k,1-s,n,d-1,-b,-a,y+1)
  else:
   r=d>2 and i>2 and not c
   v=-SR(p,o,k,1-s,n,d-1-r,-a-1,-a,y+1)
   if r and v>a:v=-SR(p,o,k,1-s,n,d-1,-a-1,-a,y+1)
   if a<v<b:v=-SR(p,o,k,1-s,n,d-1,-b,-a,y+1)
  if v>B:B=v;bm=m[:3]
  if v>a:a=v
  if a>=b:
   if not c:
    k=KL.get(y,[])
    if m[:2]not in k:KL[y]=[m[:2]]+k[:1]
    H[m[:2]]=H.get(m[:2],0)+d*d
   break
 TT[z]=(d,2 if B<=a0 else B>=b,B,bm)
 return B
def TH(P,O,K,s,q,l):
 global N,LM,KL
 L=G(P,O,K,s);N=0;LM=l;KL={};bt=L[0];d=1
 if L[1:]:
  try:
   while d<60:
    a=-X-1;r=[]
    for m in L:
     p,o,k=MK(P,O,K,s,m);n=0 if m[2]else q+1
     if a<-X:v=-SR(p,o,k,1-s,n,d-1,-X-1,X+1,1)
     else:
      v=-SR(p,o,k,1-s,n,d-1,-a-1,-a,1)
      if v>a:v=-SR(p,o,k,1-s,n,d-1,-X-1,-a,1)
     if v>a:a=v;bt=m
     r.append((-v,len(r),m))
    L=[m for*_,m in sorted(r)]
    if abs(a)>X-200:break
    d+=1
  except Ab:pass
 f,t,c,p=bt
 return''.join(NM[x]for x in p or[f,t])
TT={};H={};N=0;T=0;n=0;Z=None
while 1:
 g=Q('/game',{})
 if g['status']=='done':break
 if g['game']!=Z:Z=g['game'];TT={};H={};n+=1
 while g['status']=='your_move':
  bd,sd,q=g['position'].split();b=w=k=0
  for i,ch in enumerate(bd):
   x=1<<I[i]
   if ch in'bB':b|=x
   if ch in'wW':w|=x
   if ch in'BW':k|=x
  s=sd>'b';P,O=(w,b)if s else(b,w)
  l=max(4000,min(120000,(1100000*n-T)//12))
  if g['clock_left_ms']<60000:l=2000
  v=TH(P,O,k,s,int(q),l);T+=N
  g=Q('/move',{'game':g['game'],'move':v})or Q('/move',{'game':Z,'move':g['legal_moves'][0]})
