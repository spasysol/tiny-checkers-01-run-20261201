import os,json,urllib.request as u,random
R=random.Random(9);G=R.getrandbits
Z=[[G(64) for _ in range(5)] for _ in range(32)]
Q=[G(64) for _ in range(41)]
Y=G(64)
PM=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
PK=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
S=[[] for _ in range(32)];N=[[]for _ in S]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1)
 for dr,df in ((1,1),(1,-1),(-1,1),(-1,-1)):
  a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8:
   j=a*4+b//2;S[i].append((j,dr))
   c=r+2*dr;d=f+2*df
   if 0<=c<8 and 0<=d<8:N[i].append((j,c*4+d//2,dr))
H=0;T={};NN=0;LM=0
KL=[[0,0] for _ in range(128)]
HI=[[0]*1024 for _ in range(2)]
class X(Exception):pass
def nm(i):return 'abcdefgh'[i%4*2+(i//4&1)]+chr(49+i//4)
def ju(b,s,i,p,ph,cp,out):
 k=p%2==0;w=1 if s==0 else -1;f=0
 for m,l,dr in N[i]:
  if dr==w or k:
   q=b[m]
   if q and (q-1)//2!=s and b[l]==0:
    f=1;b[m]=0;b[i]=0;b[l]=p
    if p%2 and (l>=28 if s==0 else l<4):out.append((ph+(l,),cp+((m,q),),1))
    else:ju(b,s,l,p,ph+(l,),cp+((m,q),),out)
    b[m]=q;b[i]=p;b[l]=0
 if not f and cp:out.append((ph,cp,0))
def gn(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:ju(b,s,i,p,(i,),(),o)
 if o:return o,1
 w=1 if s==0 else -1
 for i,p in enumerate(b):
  if p and (p-1)//2==s:
   k=p%2==0
   for j,dr in S[i]:
    if (dr==w or k) and b[j]==0:o.append(((i,j),(),1 if p%2 and (j>=28 if s==0 else j<4) else 0))
 return o,0
def mk(b,m):
 global H
 ph,cp,cr=m;p=b[ph[0]];H^=Z[ph[0]][p];b[ph[0]]=0
 for q,v in cp:H^=Z[q][v];b[q]=0
 n=p+1 if cr else p;H^=Z[ph[-1]][n];b[ph[-1]]=n;H^=Y
 return p
def um(b,m,p):
 global H
 ph,cp,cr=m;H^=Y;n=p+1 if cr else p;H^=Z[ph[-1]][n];b[ph[-1]]=0
 for q,v in cp:H^=Z[q][v];b[q]=v
 H^=Z[ph[0]][p];b[ph[0]]=p
def ev(b,s):
 m=0;p=0;n=0
 for i,v in enumerate(b):
  if v:
   n+=1;A=PM if v%2 else PK;t=A[i] if v<3 else A[31-i];c=100 if v%2 else 130
   if v<3:m+=c;p+=t
   else:m-=c;p-=t
 v=m+p+m*(24-n)//96
 return v if s==0 else -v
def ab(b,s,d,a,be,pl,q):
 global NN
 NN+=1
 if NN>LM:raise X
 if q>=40:return 0
 k=H^Q[q];e=T.get(k);tm=0
 if e and e[0]>=d:
  v=e[1];v-=pl if v>90000 else -pl if v<-90000 else 0
  if e[2]==0:return v
  if e[2]==1 and v>=be:return v
  if e[2]==2 and v<=a:return v
  tm=e[3]
 mv,cp=gn(b,s)
 if not mv:return -100000+pl
 if d<=0 and not cp:return ev(b,s)
 def ok(m):
  if m==tm:return 10**7
  v=0
  for _,x in m[1]:v+=130 if x%2==0 else 100
  if v:return 100000+v*10+(3000 if m[2] else 0)
  if m in KL[pl]:return 5000
  return HI[s][m[0][0]*32+m[0][-1]]
 mv.sort(key=ok,reverse=True)
 bs=-1e9;bm=0;a0=a
 for j,m in enumerate(mv):
  p=mk(b,m);nq=0 if m[1] else q+1
  if j==0:v=-ab(b,1-s,d-1,-be,-a,pl+1,nq)
  else:
   v=-ab(b,1-s,d-1,-a-1,-a,pl+1,nq)
   if a<v<be:v=-ab(b,1-s,d-1,-be,-a,pl+1,nq)
  um(b,m,p)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:
   if not m[1]:
    KL[pl][1]=KL[pl][0];KL[pl][0]=m;HI[s][m[0][0]*32+m[0][-1]]+=d*d
   break
 fl=2 if bs<=a0 else 1 if bs>=be else 0
 w=bs+(pl if bs>90000 else -pl if bs<-90000 else 0)
 if len(T)<300000:T[k]=(d,w,fl,bm)
 return bs
def rt(b,s,mv,cp,q):
 global H,NN,LM
 H=0
 for i,v in enumerate(b):
  if v:H^=Z[i][v]
 if s:H^=Y
 n=sum(1 for v in b if v)
 LM=9000 if n>10 else 15000
 NN=0;best=mv[0];sc=[0]*len(mv);od=list(range(len(mv)))
 for d in range(2,13):
  try:
   bs=-1e9;nb=best
   for j in od:
    m=mv[j];p=mk(b,m)
    v=-ab(b,1-s,d-1,-1e9,1e9,1,0 if m[1] else q+1)
    um(b,m,p);sc[j]=v
    if v>bs:bs=v;nb=m
   best=nb;od=sorted(range(len(mv)),key=lambda j:-sc[j])
  except X:break
 return best
def ps(p,o):
 r=u.urlopen(u.Request(U+p,data=json.dumps(o).encode()),timeout=30)
 return json.load(r)
U=os.environ['MAKEFUN_ENV_URL']
C={'.':0,'b':1,'B':2,'w':3,'W':4}
while 1:
 g=ps('/game',{})
 if g['status']=='done':break
 T.clear()
 while g['status']=='your_move':
  B=[C[c] for c in g['position'][:32]];s=0 if g['colour']=='black' else 1
  mv,cp=gn(B,s)
  m=mv[0] if len(mv)==1 else rt(B,s,mv,cp,g['no_capture_plies'])
  ms=''.join(nm(x) for x in m[0]);L=g['legal_moves']
  if ms not in L:ms=L[0]
  g=ps('/move',{'game':g['game'],'move':ms})
