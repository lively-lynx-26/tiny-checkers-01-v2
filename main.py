import json as J,os,urllib.request as U
V=os.environ["MAKEFUN_ENV_URL"]
E=252645135;O=E<<4;A0=16843009;H7=A0<<7;M=2**32-1;INF=1e9
c=int.bit_count;b=int.bit_length
ur=lambda x:((x&E)<<4|(x&O&~H7)<<5)&M;ul=lambda x:((x&E&~A0)<<3|(x&O)<<4)&M;dr=lambda x:((x&E)>>4|(x&O&~H7)>>3)&M;dl=lambda x:((x&E&~A0)>>5|(x&O)>>4)&M
D=(ur,ul,dr,dl);I=(dl,dr,ul,ur)
CN=417792;AD=[0,3,6,10,16,24,34,48]
AB=Exception
N=[0];NB=[0];T={};C=[0]
def tick():
 N[0]+=1
 if N[0]>NB[0]:raise AB
def jp(p,om,ok,em,ek,kg,fd,fr,pth,cps,out):
 ext=0
 for z in fd if not kg else D:
  a=z(1<<p)&(em|ek)
  while a:
   y=a&-a;j=b(y)-1;a^=y
   l=z(1<<j)
   if l and not l&(om|ok|em|ek):
    q=b(l)-1
    e2=em&~(1<<j);k2=ek&~(1<<j)
    if not kg and q>>2==fr:out.append((pth+(q,),cps|(1<<j),1,kg));ext=1
    else:
     n1,n2=(om,ok^(1<<p)|l)if kg else(om^(1<<p)|l,ok)
     if jp(q,n1,n2,e2,k2,kg,fd,fr,pth+(q,),cps|(1<<j),out):ext=1
     else:out.append((pth+(q,),cps|(1<<j),0,kg));ext=1
 return ext
def gen(B,K,W,Q,s):
 if s:om,ok,em,ek,fd,fr=W,Q,B,K,(dr,dl),0
 else:om,ok,em,ek,fd,fr=B,K,W,Q,(ur,ul),7
 cp=[]
 x=om|ok
 while x:
  y=x&-x;p=b(y)-1;x^=y;jp(p,om,ok,em,ek,(ok>>p)&1,fd,fr,(p,),0,cp)
 if cp:
  cp.sort(key=lambda m:-c(m[1]));return cp
 mv=[];E2=~(B|K|W|Q)&M
 for P,DD,kg in((om,fd,0),(ok,D,1)):
  for zi,z in enumerate(DD):
   di=zi if kg else zi+2*s
   t=z(P)&E2
   while t:
    y=t&-t;q=b(y)-1;t^=y
    src=b(I[di](1<<q))-1
    mv.append(((src,q),0,0 if kg else q>>2==fr,kg))
 return mv
def ap(B,K,W,Q,s,m):
 p,c,cr,kg=m;A=[B,K,W,Q];o=2*s
 A[o+1 if kg else o]^=1<<p[0]
 A[o+1 if cr or kg else o]|=1<<p[-1]
 A[2-o]&=~c;A[3-o]&=~c
 return A
def ev(B,K,W,Q,s):
 v=100*(c(B)-c(W))+140*(c(K)-c(Q));x=B;y=W
 for r in range(8):v+=AD[r]*c(x&15)-AD[7-r]*c(y&15);x>>=4;y>>=4
 v+=6*(c(B&15)-c(W>>28))
 v+=6*(c(K&CN)-c(Q&CN))
 return v if s==0 else -v
def qs(B,K,W,Q,s,al,be,pl,nc):
 tick()
 v=ev(B,K,W,Q,s)
 if v>=be:return be
 if v>al:al=v
 if pl>30:return al
 ms=gen(B,K,W,Q,s)
 if not ms:return-INF+pl
 if not ms[0][1]:return al
 for m in ms:
  if not m[1]:break
  v=-qs(*ap(B,K,W,Q,s,m),1-s,-be,-al,pl+1,0)
  if v>al:al=v
  if al>=be:return be
 return al
def sr(B,K,W,Q,s,d,al,be,pl,nc):
 tick()
 if nc>=40:return 0
 if d<=0:return qs(B,K,W,Q,s,al,be,pl,nc)
 y=(B,K,W,Q,s,nc//20);e=T.get(y)
 if e and e[0]>=d:
  _,v,f,bm=e
  if f==0:return v
  if f==1 and v>=be:return v
  if f==2 and v<=al:return v
 ms=gen(B,K,W,Q,s)
 if not ms:return-INF+pl
 oa=al;bv=-INF;bs=ms[0]
 if e:
  for i,m in enumerate(ms):
   if m==e[3]:ms[0],ms[i]=ms[i],ms[0];break
 for i,m in enumerate(ms):
  n2=0 if m[1] else nc+1
  if i==0:v=-sr(*ap(B,K,W,Q,s,m),1-s,d-1,-be,-al,pl+1,n2)
  else:
   rd=d-1-(1 if d>=3 and i>=3 and not m[1] else 0)
   v=-sr(*ap(B,K,W,Q,s,m),1-s,rd,-al-1,-al,pl+1,n2)
   if al<v<be:v=-sr(*ap(B,K,W,Q,s,m),1-s,d-1,-be,-al,pl+1,n2)
  if v>bv:bv=v;bs=m
  if v>al:al=v
  if al>=be:break
 f=1 if bv>=be else 2 if bv<=oa else 0
 if len(T)>3e5:T.clear()
 T[y]=(d,bv,f,bs)
 return bv
def rt(B,K,W,Q,s,nc):
 ms=gen(B,K,W,Q,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 C[0]+=1;NB[0]=(3e4,1.6e4,9e3,5e3)[(C[0]>249)+(C[0]>599)+(C[0]>1099)]
 best=ms[0];d=1;N[0]=0
 while d<=16:
  try:
   ms.sort(key=lambda m:m!=best)
   al=-INF;bv=-INF
   for m in ms:
    v=-sr(*ap(B,K,W,Q,s,m),1-s,d-1,-INF,-al,1,0 if m[1] else nc+1)
    if v>bv:bv=v;best=m
    if v>al:al=v
   d+=1
  except AB:break
 return best
def chs(pos,legal):
 t=pos.split();s=1 if t[1]=='w' else 0;A=[0,0,0,0]
 for i,c in enumerate(t[0]):
  if c!='.':A['bBwW'.index(c)]|=1<<i
 B,K,W,Q=A
 if len(legal)==1:return legal[0]
 m=rt(B,K,W,Q,s,int(t[2]))
 if m is None:return legal[0]
 r=''.join('abcdefgh'[(p&3)*2+((p>>2)&1)]+str((p>>2)+1)for p in m[0])
 return r if r in legal else legal[0]
def post(p,b):
 q=U.Request(V+p,data=J.dumps(b).encode())
 try:return J.load(U.urlopen(q))
 except:return None
while 1:
 g=post("/game",{})
 if not g or g["status"]=="done":break
 n=g["game"]
 while g["status"]=="your_move":
  h=post("/move",{"game":n,"move":chs(g["position"],g["legal_moves"])})or post("/move",{"game":n,"move":g["legal_moves"][0]})
  if h is None:break
  g=h
