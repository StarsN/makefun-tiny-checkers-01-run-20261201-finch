import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")
if not U:sys.exit("MAKEFUN_ENV_URL not set")
X=12000
F=10**9
N=[]
for i in range(32):
 r=i//4;c=(i%4)*2+r%2;D=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  r2,f2=r+a,c+b;r3,f3=r+2*a,c+2*b
  if 0<=r2<8 and 0<=f2<8:
   m=r2*4+(f2-r2%2)//2;j=r3*4+(f3-r3%2)//2 if 0<=r3<8 and 0<=f3<8 else-1;D.append((m,j,a))
 N.append(D)
def j(b,i,p,s,h,t,o):
 k=p in(2,4)
 for m,l,a in N[i]:
  if l<0:continue
  q=b[m]
  if not q or(q<3)==(s>0)or b[l]:continue
  if not k and((s>0 and a<0)or(s<0 and a>0)):continue
  b[m]=0;b[i]=0;b[l]=p;h.append(l);t.append(m)
  if p in(1,3)and l//4==(7 if s>0 else 0):
   b[l]=p+1;o.append((tuple(h),tuple(t)));b[l]=p
  else:
   z=len(o);j(b,l,p,s,h,t,o)
   if len(o)==z:o.append((tuple(h),tuple(t)))
  h.pop();t.pop();b[m]=q;b[i]=p;b[l]=0
def v(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):j(b,i,p,s,[i],[],c)
 if c:return c,1
 o=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):
   k=p in(2,4)
   for m,l,a in N[i]:
    if not b[m] and(k or(s>0 and a>0)or(s<0 and a<0)):o.append(((i,m),()))
 return o,0
def m(b,h,t,s):
 n=b[:];p=n[h[0]]
 for q in t:n[q]=0
 n[h[0]]=0
 if p in(1,3)and h[-1]//4==(7 if s>0 else 0):p+=1
 n[h[-1]]=p
 return n
def e(b):
 t=0;n=0
 for i,p in enumerate(b):
  if not p:continue
  n+=1;r=i//4;c=(i%4)*2+r%2
  if p==1:
   v=100+2*r+(2 if 2<=r<=5 and 2<=c<=5 else 0)-(1 if c in(0,7)else 0)+(4 if r==0 and c in(2,4,6)else 0);t+=v
  elif p==3:
   v=100+2*(7-r)+(2 if 2<=r<=5 and 2<=c<=5 else 0)-(1 if c in(0,7)else 0)+(4 if r==7 and c in(1,3,5)else 0);t-=v
  elif p==2:t+=135+12-abs(2*r-7)-abs(2*c-7)
  else:t-=135+12-abs(2*r-7)-abs(2*c-7)
 return t+t*(24-n)//100
Z=[0];T={};K=[[None,None]for _ in range(64)];J={}
def o(M,t,y,b):
 def k(z):
  h,c=z
  if t is not None and h==t[0]:return-100000
  if c:
   v=0
   for q in c:v+=140 if b[q] in(2,4)else 100
   return-10000-v
  l=K[y]
  if h in l:return-5000
  return-min(J.get((h[0],h[-1]),0),2000)
 M.sort(key=k)
def r(b,s,a,f,z,y,n):
 Z[0]+=1
 if Z[0]>X:raise TimeoutError
 if n>=40:return 0
 q=(bytes(b),s);t=T.get(q);u=t[3]if t else None
 if t and t[0]>=z and(t[2]==0 or t[2]==1 and t[1]>=f or t[2]==2 and t[1]<=a):return t[1]
 M,c=v(b,s)
 if not M:return-100000+y
 if z<=0:
  if not c:return s*e(b)
  return Q(b,s,a,f,y)
 o(M,u,y,b);B=-F;W=None;A=a;g=a
 for h,cc in M:
  V=-r(m(b,h,cc,s),-s,-f,-A,z-1,y+1,0 if cc else n+1)
  if V>B:B=V;W=(h,cc)
  if B>A:A=B
  if A>=f:
   if not cc:
    l=K[y]
    if l[0]!=h:l[1]=l[0];l[0]=h
    E=(h[0],h[-1]);J[E]=J.get(E,0)+z*z
   break
 if len(T)<500000:T[q]=(z,B,1 if B>=f else(2 if B<=g else 0),W)
 return B
def Q(b,s,a,f,y):
 S=s*e(b)
 if S>=f:return f
 if S>a:a=S
 M,c=v(b,s)
 if not M:return-100000+y
 if not c:return a
 o(M,None,y,b)
 for h,cc in M:
  Z[0]+=1
  if Z[0]>X:raise TimeoutError
  V=-Q(m(b,h,cc,s),-s,-f,-a,y+1)
  if V>a:
   a=V
   if a>=f:break
 return a
def C(p,l):
 t=p.split();b=['.bBwW'.index(x)for x in t[0]];s=1 if t[1]=='b' else-1;n=int(t[2])
 def I(z):
  r=int(z[1])-1
  return r*4+(ord(z[0])-97-r%2)//2
 R=[]
 for z in l:
  h=[I(z[i:i+2])for i in range(0,len(z),2)];c=[]
  for x,y in zip(h,h[1:]):
   if abs(y//4-x//4)==2:
    q=(x//4+y//4)//2;E=((x%4)*2+x//4%2+(y%4)*2+y//4%2)//2;c.append(q*4+(E-q%2)//2)
  R.append((z,tuple(h),tuple(c)))
 R.sort(key=lambda z:-len(z[2]));V=R[0][0];Z[0]=0
 try:
  for z in range(1,16):
   A=-F;S=-F;W=None
   for z0,h,c in R:
    V0=-r(m(b,h,c,s),-s,-F,-A,z-1,1,0 if c else n+1)
    if V0>S:S=V0;W=z0
    if V0>A:A=V0
   if W is not None:V=W
   R.sort(key=lambda z:z[0]!=V)
 except TimeoutError:pass
 return V
def H(p,d):
 q=u.Request(U+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q)as z:return json.load(z)
def main():
 while True:
  G=H("/game",{})
  if G["status"]=="done":break
  while G["status"]=="your_move":
   G=H("/move",{"game":G["game"],"move":C(G["position"],G["legal_moves"])})
 print(f"done: {G['wins']} won, {G['draws']} drawn, {G['losses']} lost",file=sys.stderr)
if __name__=="__main__":main()
