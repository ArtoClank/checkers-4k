import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
L=int(os.environ.get("NODES",12000));M=0xFFFFFFFF;E=0xF0F0F0F;O=0xF0F0F0F0;A=0x1010101;B=0x80808080
def S(s):
 a=s&E;b=s&O
 return(a<<4|(b&~B)<<5,(a&~A)<<3|b<<4,a>>4|(b&~B)>>3,(a&~A)>>5|b>>4)
DR=((1,-1),(1,1),(-1,-1),(-1,1));bc=int.bit_count
T={};N=0
class X(Exception):pass
def P(m,W,E2,G):
 x=0;SP=S(m);SE=S(E2)
 for d in G:
  J=SP[d]&W
  if J:
   K=J&SE[3-d]
   if K:x|=S(K)[3-d]&m
 return x
def F(om,ok,em,ek,sd,sq,ik,ph,cm,ck,out):
 oc=om|ok|em|ek;r=sq>>2;f=(sq&3)*2+(r&1);fd=0;dr0=1 if sd==0 else -1
 for dr,df in DR:
  if not ik and dr!=dr0:continue
  mr=r+dr;mf=f+df;lr=r+2*dr;lf=f+2*df
  if not(0<=lr<8 and 0<=lf<8):continue
  m=mr*4+(mf-(mr&1))//2;l=lr*4+(lf-(lr&1))//2;mb=1<<m;lb=1<<l
  if oc&lb:continue
  if em&mb:pm,pk=mb,0
  elif ek&mb:pm,pk=0,mb
  else:continue
  fd=1
  if ik:a,b=om,ok^(1<<sq)^lb
  else:a,b=om^(1<<sq)^lb,ok
  c,d=em^pm,ek^pk;e,f2=cm|pm,ck|pk;ph.append(l)
  if not ik and (l>>2)==(7 if sd==0 else 0):out.append((tuple(ph),(e,f2)))
  else:F(a,b,c,d,sd,l,ik,ph,e,f2,out)
  ph.pop()
 if not fd and len(ph)>1:out.append((tuple(ph),(cm,ck)))
def G(bm,bk,wm,wk,sd):
 E2=M^(bm|bk|wm|wk)
 if sd==0:W,Cm,Ck,GD=wm|wk,bm,bk,(0,1)
 else:W,Cm,Ck,GD=bm|bk,wm,wk,(2,3)
 C0=P(Cm,W,E2,GD)
 if Ck:C0|=P(Ck,W,E2,(0,1,2,3))
 if C0:
  out=[];m=C0
  while m:
   s=m&-m;sq=s.bit_length()-1;m^=s
   if sd==0:F(bm,bk,wm,wk,sd,sq,1 if Ck&s else 0,[sq],0,0,out)
   else:F(wm,wk,bm,bk,sd,sq,1 if Ck&s else 0,[sq],0,0,out)
  return out,True
 out=[];Bb=Cm|Ck;m=Bb;dr0=1 if sd==0 else -1
 while m:
  s=m&-m;sq=s.bit_length()-1;m^=s;r=sq>>2;f=(sq&3)*2+(r&1);ik=1 if Ck&s else 0
  for dr,df in DR:
   if not ik and dr!=dr0:continue
   x=r+dr;y=f+df
   if 0<=x<8 and 0<=y<8:
    t=x*4+(y-(x&1))//2
    if E2>>t&1:out.append(((sq,t),(0,0)))
 return out,False
def V(bm,bk,wm,wk,sd):
 a=bc(bm);b=bc(bk);c=bc(wm);d=bc(wk);t=a+b+c+d
 m=(a-c)*100+(b-d)*130;s=m+((m*(24-t))>>6)
 s+=(bc(bm&0xFFF00000)-bc(wm&0xFFF))*5
 s+=(bc(bm&0xFF000000)-bc(wm&0xFF))*10
 s+=(bc(bm&0x666600)-bc(wm&0x666600))*4
 Bb=bm|bk;W=wm|wk;E2=M^(Bb|W);SB=S(Bb);SW=S(W)
 x=bc((SB[0]|SB[1])&E2);y=bc((SW[2]|SW[3])&E2)
 return(s+(x-y)*2) if sd==0 else -(s+(x-y)*2)
def J(bm,bk,wm,wk,sd,mv):
 ph,(cm,ck)=mv;f,t=ph[0],ph[-1];fb,tb=1<<f,1<<t
 if sd==0:om,ok,em,ek=bm,bk,wm,wk
 else:om,ok,em,ek=wm,wk,bm,bk
 em^=cm;ek^=ck
 if ok&fb:ok^=fb^tb
 elif (t>>2)==(7 if sd==0 else 0):om^=fb;ok^=tb
 else:om^=fb^tb
 if sd==0:return om,ok,em,ek
 return em,ek,om,ok
def R(bm,bk,wm,wk,sd,dp,al,be,pl):
 global N
 N+=1
 if N>L:raise X
 k=(bm,bk,wm,wk,sd);e=T.get(k);tm=None
 if e is not None and e[0]>=dp:
  if e[2]==0:return e[1]
  if e[2]==1:al=max(al,e[1])
  else:be=min(be,e[1])
  if al>=be:return e[1]
  tm=e[3]
 mv,ic=G(bm,bk,wm,wk,sd)
 if not mv:return -9999+pl
 if dp<=0 and not ic:return V(bm,bk,wm,wk,sd)
 if tm is not None and tm in mv:mv.remove(tm);mv.insert(0,tm)
 elif ic:mv.sort(key=lambda m:bc(m[1][0]|m[1][1]),reverse=True)
 best=-10**9;bmv=mv[0];a=al
 for m in mv:
  nb,nk,nw,nx=J(bm,bk,wm,wk,sd,m)
  v=-R(nb,nk,nw,nx,1-sd,dp-1,-be,-a,pl+1)
  if v>best:best=v;bmv=m
  if best>a:a=best
  if a>=be:break
 T[k]=(dp,best,1 if best>=be else 2 if best<=al else 0,bmv)
 return best
def W(bm,bk,wm,wk,sd):
 global N
 mv,_=G(bm,bk,wm,wk,sd)
 if len(mv)==1:return mv[0]
 best=mv[0]
 for d in range(1,13):
  N=0
  try:
   bmv=mv[0];a=-10**9
   for m in mv:
    nb,nk,nw,nx=J(bm,bk,wm,wk,sd,m)
    v=-R(nb,nk,nw,nx,1-sd,d-1,-10**9,-a,1)
    if v>a:a=v;bmv=m
   best=bmv
  except X:break
 return best
def Q(p):
 t,s,_=p.split();B=[0]*4
 for i,ch in enumerate(t):
  k="bBwW".find(ch)
  if k>=0:B[k]|=1<<i
 return B[0],B[1],B[2],B[3],0 if s=="b" else 1
def Y(i):
 r=i>>2;f=(i&3)*2+(r&1);return chr(97+f)+str(r+1)
def I(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q) as r:return json.load(r)
while True:
 g=I("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  bm,bk,wm,wk,sd=Q(g["position"])
  mv=W(bm,bk,wm,wk,sd)
  ms="".join(map(Y,mv[0]))
  g=I("/move",{"game":g["game"],"move":ms})
