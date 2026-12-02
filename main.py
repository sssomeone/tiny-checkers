import json,os,sys,http.client as h,urllib.parse as p
U=p.urlparse(os.environ["MAKEFUN_ENV_URL"])
def cn():return h.HTTPConnection(U.hostname,U.port or 80,timeout=10)
CN=cn()
BG=300000
MT=100000
IF=10**9
KG=130
R=[i>>2 for i in range(32)]
F=[(i&3)*2+(i>>2&1)for i in range(32)]
ST=[[-1]*4 for _ in range(32)]
JM=[[-1]*4 for _ in range(32)]
for s in range(32):
 for d in range(4):
  a=1 if d<2 else-1
  e=-1 if d%2==0 else 1
  r,f=R[s]+a,F[s]+e
  if 0<=r<8 and 0<=f<8:ST[s][d]=r*4+f//2
  r+=a;f+=e
  if 0<=r<8 and 0<=f<8:JM[s][d]=r*4+f//2
PM=[5*R[i]+(8 if R[i]==0 else 0)+(3 if 2<=F[i]<=5 else 0)for i in range(32)]
PK=[max(0,9-(abs(F[i]-3.5)+abs(R[i]-3.5)))for i in range(32)]
TT={}
KL={}
ND=[0]
class AB(Exception):pass
DR={1:(0,1),2:(0,1,2,3),-1:(2,3),-2:(0,1,2,3)}
def cf(b,s,p,w,y,t,o):
 v=0
 for d in DR[p]:
  m=ST[s][d];l=JM[s][d]
  if m<0 or l<0:continue
  q=b[m]
  if q and q*w<0 and b[l]==0:
   v=1;b[m]=0;b[s]=0
   z=p==w and(l>=28 if w==1 else l<4)
   b[l]=2*w if z else p
   if z:o.append((y+(l,),t+(m,)))
   else:cf(b,l,p,w,y+(l,),t+(m,),o)
   b[l]=0;b[m]=q;b[s]=p
 if not v and len(y)>1:o.append((y,t))
def gm(b,w):
 a=[]
 for s in range(32):
  p=b[s]
  if p and p*w>0:cf(b,s,p,w,(s,),(),a)
 if a:return a
 return[((s,ST[s][d]),())for s in range(32)if b[s]and b[s]*w>0 for d in DR[b[s]]if ST[s][d]>=0 and b[ST[s][d]]==0]
def hq(b,w):
 return any(ST[s][t]>=0 and b[ST[s][t]]==0 for s in range(32)if b[s]and b[s]*w>0 for t in DR[b[s]])
def am(b,m,w):
 y,t=m
 a=b[:];p=a[y[0]];a[y[0]]=0
 for x in t:a[x]=0
 e=y[-1]
 if p==w and(e>=28 if w==1 else e<4):p=2*w
 a[e]=p
 return a
def ev(b,w):
 s=0;m=0;n=0
 for i,p in enumerate(b):
  if p==1:s+=100+PM[i];m+=100;n+=1
  elif p==2:s+=KG+PK[i];m+=KG;n+=1
  elif p==-1:s-=100+PM[31-i];m-=100;n+=1
  elif p==-2:s-=KG+PK[31-i];m-=KG;n+=1
 s+=m*(24-n)//48
 return s if w==1 else-s
def om(m,w,t,y):
 l=KL.get(y)
 a=sorted(m,key=lambda z:(-10000-100*len(z[1]))if z[1]else-(500 if(w==1 and z[0][-1]>=28)or(w==-1 and z[0][-1]<4)else 0)-(R[z[0][-1]]if w==1 else 7-R[z[0][-1]])-(800 if l and(z[0][0],z[0][-1])in l else 0))
 if t is not None and t in a:a.remove(t);a.insert(0,t)
 return a
def qc(b,w,a,z,y):
 ND[0]+=1
 if ND[0]>BG:raise AB
 d=[]
 for s in range(32):
  p=b[s]
  if p and p*w>0:cf(b,s,p,w,(s,),(),d)
 if not d:
  if not hq(b,w):return-MT+y
  return ev(b,w)
 r=-IF
 for m in om(d,w,None,y):
  x=-qc(am(b,m,w),-w,-z,-a,y+1)
  if x>r:r=x
  if r>a:a=r
  if a>=z:break
 return r
def sc(b,w,d,a,z,y):
 ND[0]+=1
 if ND[0]>BG:raise AB
 k=(tuple(b),w);t=TT.get(k);u=None
 if t and t[0]>=d:
  _,x,n,m=t;u=m
  if n==0:return x
  if n==1:a=max(a,x)
  else:z=min(z,x)
  if a>=z:return x
 if d<=0:return qc(b,w,a,z,y)
 m=gm(b,w)
 if not m:return-MT+y
 r=-IF;h=None;o=a
 for x in om(m,w,u,y):
  v=-sc(am(b,x,w),-w,d-1,-z,-a,y+1)
  if v>r:r=v;h=x
  if r>a:a=r
  if a>=z:
   if not x[1]:KL.setdefault(y,set()).add((x[0][0],x[0][-1]))
   break
 TT[k]=(d,r,2 if r<=o else 1 if r>=z else 0,h)
 return r
def ms(m):
 return"".join("abcdefgh"[F[x]]+str(R[x]+1)for x in m[0])
def rs(b,w,m,d):
 a=om(m,w,None,0);h=a[0];x=-IF;z=-IF
 for y in a:
  v=-sc(am(b,y,w),-w,d-1,-IF,-z,1)
  if v>x:x=v;h=y
  if v>z:z=v
 return h
def ch(b,w):
 m=gm(b,w)
 if not m:return
 if len(m)==1:return ms(m[0])
 ND[0]=0
 try:h=rs(b,w,m,8)
 except AB:
  ND[0]=0
  try:return ms(rs(b,w,m,4))
  except AB:return ms(m[0])
 if ND[0]<4000:
  ND[0]=0
  try:h=rs(b,w,m,9)
  except AB:pass
 return ms(h)
def bo(t):
 return[{"b":1,"B":2,"w":-1,"W":-2}.get(x,0)for x in t.split()[0]]
def po(p,y):
 global CN
 d=json.dumps(y).encode()
 for _ in range(2):
  try:
   CN.request("POST",p,d,{"content-type":"application/json"})
   r=CN.getresponse();o=json.loads(r.read())
   if r.status>=400:sys.exit(r.status)
   return o
  except(h.HTTPException,OSError):
   CN=cn()
 sys.exit(1)
def main():
 while 1:
  g=po("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   w=1 if g["colour"]=="black" else-1
   b=bo(g["position"]);v=ch(b,w)
   if v is None:v=g["legal_moves"][0]
   g=po("/move",{"game":g["game"],"move":v})
if __name__=="__main__":main()
