import json,os,urllib.request as R
U=os.environ['MAKEFUN_ENV_URL']
F='abcdefgh'
RK=[i//4 for i in range(32)]
FL=[(i&3)*2+(i>>2&1) for i in range(32)]
ST=[];JP=[];DD=((1,-1),(1,1),(-1,-1),(-1,1))
for q in range(32):
 for dr,df in DD:
  r=RK[q]+dr;f=FL[q]+df
  ST.append(r*4+f//2 if 0<=r<8 and 0<=f<8 else -1)
  r+=dr;f+=df
  JP.append(r*4+f//2 if 0<=r<8 and 0<=f<8 else -1)
MP=[0]*32;KP=[0]*32;PS=[0,MP,KP,[0]*32,[0]*32]
AV=[0,1,3,6,10,15,22,0]
for q in range(32):
 r=RK[q];f=FL[q];v=AV[r]
 if 2<=r<=5 and 2<=f<=5:v+=4
 if f in (0,7):v-=2
 if r==0:v+=6 if f in (2,6) else 3 if f==4 else 0
 MP[q]=v;k=(min(f,7-f)+min(r,7-r))*4-10;KP[q]=k;PS[3][31-q]=-v;PS[4][31-q]=-k
VL=[0,100,300,-100,-300]
DG=((range(2),range(4)),(range(2,4),range(4)))
TR=bytes.maketrans(b'.bBwW',bytes([0,1,2,3,4]))
T={};N=0;B=24000;W=1000000
KL=[[0,0] for _ in range(64)]
HS=[[0]*32 for _ in range(32)]
OW=((0,1,1,0,0),(0,0,0,1,1));EN=((3,4),(1,2))
class A(Exception):pass
def hx(b,sd):
 en=EN[sd];ow=OW[sd];r=0
 for q,p in enumerate(b):
  if not ow[p]:continue
  for d in DG[sd][p%2==0]:
   t=ST[q*4+d];l=JP[q*4+d]
   if l>=0 and not b[l] and b[t] in en:return 2
   if t>=0 and not b[t]:r=1
 return r
def jp(a,q,sd,kg,pa,cp,mv,en):
 an=False
 for d in DG[sd][kg]:
  m=ST[q*4+d];l=JP[q*4+d]
  if l<0 or a[l] or a[m] not in en:continue
  an=True;v=a[m];a[m]=0
  if not kg and (l>=28 if sd==0 else l<4):mv.append((pa+(l,),cp+(m,)))
  else:jp(a,l,sd,kg,pa+(l,),cp+(m,),mv,en)
  a[m]=v
 if not an and cp:mv.append((pa,cp))
def gn(b,sd):
 a=bytearray(b);mv=[];ow=OW[sd];en=EN[sd]
 for q,p in enumerate(b):
  if not ow[p]:continue
  a[q]=0;jp(a,q,sd,p%2==0,(q,),(),mv,en);a[q]=p
 if mv:return mv
 for q,p in enumerate(b):
  if not ow[p]:continue
  for d in DG[sd][p%2==0]:
   t=ST[q*4+d]
   if t>=0 and not a[t]:mv.append(((q,t),()))
 return mv
def ap(b,pa,cp):
 a=bytearray(b);p=a[pa[0]];a[pa[0]]=0
 for x in cp:a[x]=0
 if p==1 and pa[-1]>=28:p=2
 elif p==3 and pa[-1]<4:p=4
 a[pa[-1]]=p;return bytes(a)
def ev(b,sd):
 s=0;n=0
 for q,p in enumerate(b):
  if p:s+=VL[p]+PS[p][q];n+=1
 s+=s*(24-n)//128
 return s if sd==0 else -s
def sr(b,sd,d,al,be,q,pl):
 global N
 N+=1
 if N>B:raise A
 if q>=40:return 0
 e=None
 if d>0:
  k=(b,sd);e=T.get(k)
  if e and e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1 and e[1]>=be:return e[1]
   if e[2]==2 and e[1]<=al:return e[1]
  mv=gn(b,sd)
  if not mv:return pl-W//10
  if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
  mv.sort(key=lambda m:(-len(m[1]),-(m[0] in KL[pl]),-HS[m[0][0]][m[0][-1]]))
 else:
  x=hx(b,sd)
  if x==0:return pl-W//10
  if x==1:return ev(b,sd)
  mv=gn(b,sd)
 v=-W;bs=None;a0=al
 for m in mv:
  s=-sr(ap(b,m[0],m[1]),1-sd,d-1,-be,-al,q+1 if not m[1] else 0,pl+1)
  if s>v:v=s;bs=m
  if v>al:al=v
  if al>=be:
   if d>0 and not m[1]:
    KL[pl][1]=KL[pl][0];KL[pl][0]=m[0];HS[m[0][0]][m[0][-1]]+=d*d
   break
 if d>0:T[k]=(d,v,0 if a0<v<be else 1 if v>=be else 2,bs)
 return v
def rt(b,sd,q):
 global N
 mv=gn(b,sd)
 if len(mv)==1:return mv[0]
 N=0;best=mv[0]
 if len(T)>150000:T.clear()
 for d in range(1,16):
  try:
   mv.sort(key=lambda m:m!=best);v=-W
   for i,m in enumerate(mv):
    c=ap(b,m[0],m[1]);nq=q+1 if not m[1] else 0
    s=-sr(c,1-sd,d-1,-W,-v if i else W,nq,1)
    if i and s>v:s=-sr(c,1-sd,d-1,-W,W,nq,1)
    if s>v:v=s;best=m
  except A:break
 return best
def post(p,o):
 r=R.Request(U+p,data=json.dumps(o).encode())
 try:
  with R.urlopen(r) as x:return json.load(x)
 except Exception:raise RuntimeError(p)
def main():
 while True:
  g=post('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   pt=g['position'].split();sd=0 if pt[1]=='b' else 1
   ms=''.join(F[FL[q]]+str(RK[q]+1) for q in rt(pt[0].encode().translate(TR),sd,int(pt[2]))[0])
   if ms not in g['legal_moves']:ms=g['legal_moves'][0]
   try:g=post('/move',{'game':g['game'],'move':ms})
   except RuntimeError:g=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
if __name__=='__main__':main()
