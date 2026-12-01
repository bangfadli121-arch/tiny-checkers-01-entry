import json,os,urllib.request as u
V=os.getenv("MAKEFUN_ENV_URL")
M=10**5
S=[-1]*128;J=[-1]*128
A=[0,0,2,4,7,11,16,0];P=[0]*32;G=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  c=r+a;e=f+b
  if 0<=c<8>e>=0:S[q*4+d]=c*4+(e>>1)
  c+=a;e+=b
  if 0<=c<8>e>=0:J[q*4+d]=c*4+(e>>1)
 m=A[r];m+=3*(1<r<6)*(1<f<6);m-=f%7==0;m+=[0,0,8,0,4,0,8,0][f]*(r==0)
 P[q]=m;G[q]=3*(min(f,7-f)+min(r,7-r))-6
Q=P[::-1];H=G[::-1]
def jp(a,b,k,c,d,o,t,n,w,v):
 y=0
 for x in range(c,d+1):
  l=J[b*4+x];h=S[b*4+x]
  if l<0 or o>>l&1 or ~t>>h&1:continue
  y=1;p=n|1<<h
  if not k and w>>l&1:v.append(a|l<<5|1024|p<<11)
  else:jp(a,l,k,c,d,o&~(1<<h),t&~(1<<h),p,w,v)
 if not y and n:v.append(a|b<<5|n<<11)
def gn(B,W,K,d):
 u=(B,W)[d];t=(W,B)[d];o=B|W;c=(15<<28,15)[d];e=(0,2)[d];v=[];z=[]
 p=u
 while p:l=p&-p;z+=[l.bit_length()-1];p^=l
 for q in z:
  k=K>>q&1;jp(q,q,k,(e,0)[k],(e+1,3)[k],o&~(1<<q),t,0,c,v)
 if v:return list(dict.fromkeys(v))
 for q in z:
  k=K>>q&1
  for x in range((e,0)[k],(e+2,4)[k]):
   w=S[q*4+x]
   if w>=0 and ~o>>w&1:v.append(q|w<<5|1024*(not k and c>>w&1))
 return v
def vl(B,W,K,d):
 m=0;p=0
 for b,X,Y,s in((B,P,G,1),(W,Q,H,-1)):
  while b:
   l=b&-b;t=l.bit_length()-1;b^=l
   if K>>t&1:m+=130*s;p+=Y[t]*s
   else:m+=100*s;p+=X[t]*s
 n=B.bit_count()+W.bit_count();t=m*(24-n);s=m+p+int(t/96)
 return s*(1-d*2)
def ap(B,W,K,d,f,t,c,p):
 X=(B,W)[d];X=(X^1<<f)|1<<t
 if d:B,W=B&~p,X
 else:B,W=X,W&~p
 K&=~p
 K^=1<<f|1<<t if K>>f&1 else 1<<t if c else 0
 return B,W,K
class Ab(Exception):pass
def mk():
 T={};E=[0]*256;I=[0]*2048;N=[0];L=[9e9];R=[0]
 def od(m,y,t,K,d):
  a=E[y*2];b=E[y*2+1];h=d*1024
  def ky(n):
   c=n>>11
   return 1<<62 if n==t else(1<<61)+((c.bit_count()*4+(c&K).bit_count())<<4)+(n>>10&1) if c else 1<<60 if n>>10&1 else(1<<59)+1 if n==a else 1<<59 if n==b else I[h+(n&31)*32+((n>>5)&31)]
  m.sort(key=ky,reverse=True)
 def ng(B,W,K,d,q,y,p,a,b):
  N[0]+=1
  if N[0]>=L[0]:raise Ab
  if q>=40:return 0
  m=gn(B,W,K,d)
  if not m:return-M+y
  if R[0]+y>=400:return 0
  c=m[0]>>11!=0
  if y>=128 or p<=0 and not c:
   s=vl(B,W,K,d);return s-q if s>40 else s+q if s<-40 else s
  if p<0:p=0
  k=(B,W,K,d,q,R[0]+y);e=T.get(k);t=-1
  if e and e[0]>=p:
   s=e[1];s+=y*((s<-M+128)-(s>M-128))
   if e[2]==1 or e[2]==2 and s>=b or e[2]==3 and s<=a:return s
   t=e[3]
  od(m,y,t,K,d)
  w=a;v=-M-1;h=m[0]
  for n in m:
   f=n&31;g=(n>>5)&31;r=n>>10&1;o=n>>11
   B2,W2,K2=ap(B,W,K,d,f,g,r,o)
   s=-ng(B2,W2,K2,d^1,0 if o else q+1,y+1,p-1,-b,-a)
   if s>v:v=s;h=n
   if s>a:a=s
   if a>=b:
    if not o and not r:
     if E[y*2]!=n:E[y*2+1]=E[y*2];E[y*2]=n
     I[d*1024+f*32+g]+=p*p+1
    break
  T[k]=(p,v+y if v>M-128 else v-y if v<-M+128 else v,3 if v<=w else 2 if v>=b else 1,h)
  return v
 def rt(B,W,K,d,q,r,b):
  R[0]=r;T.clear();E[:]=[0]*256;I[:]=[0]*2048;N[0]=0
  m=gn(B,W,K,d)
  if len(m)==1:return m[0]
  o=[[x,0]for x in m];h=m[0];w=-M-1
  for p in range(1,65):
   L[0]=9e9 if p==1 else b;a=-M-1
   try:
    for t in o:
     n=t[0];f=n&31;g=(n>>5)&31;c=n>>10&1;s=n>>11
     B2,W2,K2=ap(B,W,K,d,f,g,c,s)
     t[1]=-ng(B2,W2,K2,d^1,0 if s else q+1,1,p-1,-M-1,-a)
     if t[1]>a:a=t[1]
   except Ab:break
   o.sort(key=lambda x:-x[1]);h=o[0][0];w=o[0][1]
   if w>M-200:break
  OT[0]+=N[0]
  return h
 return rt
def pt(a,b):return json.load(u.urlopen(V+a,json.dumps(b).encode()))
def ps(p):
 b,d,q=p.split();B=W=K=0
 for i,c in enumerate(b):
  B|=1<<i if c in'bB' else 0;W|=1<<i if c in'wW' else 0;K|=1<<i if c in'BW' else 0
 return B,W,K,d!='b',int(q)
def lm(s):
 a=[(int(s[i+1])-1)*4+((ord(s[i])-97)>>1)for i in range(0,len(s),2)];c=0
 for x,y in zip(a,a[1:]):
  if abs(y-x)>6:c|=1<<(x+y+(x>>2&1))//2
 return a[0],a[-1],c
BG=[2,3,4,6,9,12,16,20,24,28,32,36]
OT=[0]
rt=mk()
while(g:=pt("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  B,W,K,d,q=ps(g["position"]);f=max(.12,1-OT[0]/16e6);n=max(1200,int(BG[g["level"]]*f*1000))
  m=rt(B,W,K,d,q,g["plies"],n)
  a,b,c=m&31,(m>>5)&31,m>>11;L=g["legal_moves"]
  g=pt("/move",{"game":g["game"],"move":next((s for s in L if lm(s)==(a,b,c)),L[0])})
