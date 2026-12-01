import json,os,sys,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
X=12000
F="abcdefgh"
N=[]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2;D=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  r2,f2=r+a,f+b;r3,f3=r+2*a,f+2*b
  if 0<=r2<8 and 0<=f2<8 and f2%2==r2%2:D.append((r2*4+(f2-r2%2)//2,r3*4+(f3-r3%2)//2 if 0<=r3<8 and 0<=f3<8 else-1,a))
 N.append(D)
A=[0,0,2,5,8,12,17,0]
P=[0]*32;Y=[0]*32
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2;v=A[r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))
 v+=r==0 and(7 if f in(2,6)else 4 if f==4 else 0)
 P[i]=v;Y[i]=2*(min(f,7-f)+min(r,7-r))-5
def L(b,m,j,w,k,a):
 q=b[m]
 return j>=0 and q and(q<3)!=(w>0)and not b[j]and(k or(w>0 and a>0)or(w<0 and a<0))
def d(b,i,p,w,k,h,c,o):
 E=7 if w>0 else 0
 for m,j,a in N[i]:
  if not L(b,m,j,w,k,a):continue
  q=b[m]
  b[m]=0;b[i]=0;b[j]=p;h.append(j);c.append(m)
  if p in(1,3)and j//4==E:
   b[j]=p+1;o.append((tuple(h),tuple(c)))
  else:
   z=len(o);d(b,j,p,w,k,h,c,o)
   if len(o)==z:o.append((tuple(h),tuple(c)))
  h.pop();c.pop();b[m]=q;b[i]=p;b[j]=0
def g(b,w):
 o=[]
 for i,p in enumerate(b):
  if p==0 or(p<3)!=(w>0):continue
  k=p in(2,4)
  for m,j,a in N[i]:
   if L(b,m,j,w,k,a):d(b,i,p,w,k,[i],[],o);break
 return o
def v(b,w):
 c=g(b,w)
 if c:return c,1
 o=[]
 for i,p in enumerate(b):
  if p==0 or(p<3)!=(w>0):continue
  k=p in(2,4)
  for m,j,a in N[i]:
   if b[m]==0 and(k or(w>0 and a>0)or(w<0 and a<0)):o.append(([i,m],()))
 return o,0
def m(b,h,c,w):
 n=b[:];p=n[h[0]]
 for q in c:n[q]=0
 n[h[0]]=0
 if p in(1,3)and h[-1]//4==(7 if w>0 else 0):p+=1
 n[h[-1]]=p
 return n
def e(b):
 t=0;q=0;n=0
 for i,p in enumerate(b):
  if p:n+=1;t+=(100,140,-100,-140)[p-1];q+=(P[i],Y[i],-P[31-i],-Y[31-i])[p-1]
 return t+q+t*(24-n)//120
Z=[0];T={};K=[[0,0]for _ in range(13)];J={}
def o(M,b,t,y=0):
 def k(z):
  h,c=z
  if t is not None and h==t[0]:return-10000
  if c:
   s=0
   for q in c:s+=140 if b[q] in(2,4)else 100
   return-s-len(c)
  l=K[y]
  if h in l:return-5000+1000*(l[1]==h)
  return-min(J.get((h[0],h[-1]),0),2000)
 M.sort(key=k)
def r(b,w,a,f,z,y,n):
 Z[0]+=1
 if Z[0]>X:raise TimeoutError
 if n>=40:return 0
 q=(bytes(b),w);t=T.get(q);u=t[3]if t else None
 if t and t[0]>=z and(t[2]==0 or t[2]==1 and t[1]>=f or t[2]==2 and t[1]<=a):return t[1]
 M,c=v(b,w)
 if not M:return-100000+y
 if z<=0:
  if not c:return w*e(b)
  return Q(b,w,a,f,y)
 o(M,b,u,y);B=-10**9;W=M[0];A=a
 for h,cc in M:
  V=-r(m(b,h,cc,w),-w,-f,-A,z-1,y+1,0 if cc else n+1)
  if V>B:B=V;W=(h,cc)
  if B>A:A=B
  if A>=f:
   if not cc:
    l=K[y]
    if l[0]!=h:l[1]=l[0];l[0]=h
    E=(h[0],h[-1]);J[E]=J.get(E,0)+z*z
   break
 if len(T)<400000:T[q]=(z,B,1 if B>=f else(2 if B<=a else 0),W)
 return B
def Q(b,w,a,f,y):
 S=w*e(b)
 if S>=f:return f
 if S>a:a=S
 M,c=v(b,w)
 if not M:return-100000+y
 if not c:return a
 o(M,b,None)
 for h,cc in M:
  if Z[0]>X:raise TimeoutError
  Z[0]+=1
  V=-Q(m(b,h,cc,w),-w,-f,-a,y+1)
  if V>a:
   a=V
   if a>=f:break
 return a
def C(p,l):
 t=p.split()
 b=['.bBwW'.index(x)for x in t[0]];w=1 if t[1]=='b' else-1;n=int(t[2])
 def I(z):
  f=F.index(z[0]);r=int(z[1])-1
  return r*4+(f-r%2)//2
 R=[]
 for z in l:
  h=[I(z[i:i+2])for i in range(0,len(z),2)];c=[]
  for A,B in zip(h,h[1:]):
   if abs(B//4-A//4)==2:
    q=A//4;u=(q+B//4)//2;E=((A%4)*2+q%2+(B%4)*2+B//4%2)//2
    c.append(u*4+(E-u%2)//2)
  R.append((z,h,tuple(c)))
 R.sort(key=lambda z:-len(z[2]));V=R[0][0];Z[0]=0
 try:
  for z in range(1,13):
   A=-10**9;f=10**9;W=None;S=-10**9
   for z0,h,c in R:
    V0=-r(m(b,h,c,w),-w,-f,-A,z-1,1,0 if c else n+1)
    if V0>S:S=V0;W=z0
    if V0>A:A=V0
   if W is not None:V=W
   R.sort(key=lambda z:z[0]!=V)
 except TimeoutError:pass
 return V
def H(p,d):
 q=u.Request(U+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q)as z:return json.load(z)
while True:
 G=H("/game",{})
 if G["status"]=="done":break
 while G["status"]=="your_move":
  G=H("/move",{"game":G["game"],"move":C(G["position"],G["legal_moves"])})
print(f"done: {G['wins']} won, {G['draws']} drawn, {G['losses']} lost",file=sys.stderr)
