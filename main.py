import json,os,urllib.request as U
E=os.getenv("MAKEFUN_ENV_URL")
bc=int.bit_count;BT={1<<i:i for i in range(32)};CRM=[4026531840,15];MT=10**5
ST=[];MM=[[],[],[]];PM=[];PK=[];NM=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);NM.append(chr(97+f)+str(r+1));pm=[0,2,5,8,13,20,28,0][r];mb=mw=mk=0
 PM.append(pm);PK.append(min(f,7-f)+min(r,7-r))
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,f1=r+dr,f+df;v=r1*4+(f1>>1)if 0<=r1<8 and 0<=f1<8 else-1;ST.append(v)
  if v>=0:
   mk|=1<<v;mb|=1<<v if dr>0 else 0;mw|=1<<v if dr<0 else 0
 for i,vv in enumerate((mb,mw,mk)):MM[i].append(vv)
B=W=K=SD=Q=ND=LIM=AB=0;UN=[];TT={};HS=[0]*2048;KL=[0]*64
def ev():
 sc=mat=mo=0;occ=B|W;no=~occ;m=occ
 while m:
  l=m&-m;s=BT[l];m^=l;k=K>>s&1;sg=1 if B>>s&1 else-1;i=s if sg>0 else 31-s
  sc+=sg*(PK[i]if k else PM[i]);mat+=sg*(100+200*k);mo+=sg*bc(MM[2*k or sg<0][s]&no)
 sc+=mat+3*mo+mat*(24-bc(occ))//80
 return sc if not SD else-sc
def J(st,s,kg,d0,d1,occ,th,taken,mv,ps):
 anyj=0
 for d in range(d0,d1+1):
  md=ST[s*4+d]
  if md<0:continue
  ln=ST[md*4+d]
  if ln<0 or occ>>ln&1 or not th>>md&1:continue
  anyj=1;t=taken|(1<<md)
  if not kg and CRM[SD]>>ln&1:mv.append((st|(ln<<5)|(1<<10),t,ps+NM[ln]))
  else:J(st,ln,kg,d0,d1,occ&~(1<<md),th&~(1<<md),t,mv,ps+NM[ln])
 if not anyj and taken:mv.append((st|(s<<5),taken,ps))
def A(c=0):
 us,th=(B,W)if not SD else(W,B);occ=B|W;mv=[];stp=[];m=us
 while m:
  l=m&-m;s=BT[l];m^=l;k=K>>s&1;d0=2*(SD and not k);d1=1+2*(k or SD)
  for d in range(d0,d1+1):
   md=ST[s*4+d]
   if md>=0:
    if th>>md&1:
     ln=ST[md*4+d]
     if ln>=0 and not occ>>ln&1:J(s,s,k,d0,d1,occ&~l,th,0,mv,NM[s]);break
    elif not c and not occ>>md&1:stp.append((s|(md<<5)|((not k and CRM[SD]>>md&1)<<10),0,NM[s]+NM[md]))
 return mv if mv else stp
def M(mv):
 global B,W,K,SD,Q
 m,t=mv[:2];UN.append((B,W,K,SD,Q));a=m&31;b=m>>5&31;cr=m>>10&1;wk=K>>a&1
 if not SD:B=B^(1<<a)|(1<<b);W&=~t
 else:W=W^(1<<a)|(1<<b);B&=~t
 K=(K&~t)^((1<<a)|(1<<b)if wk else(1<<b)if cr else 0)
 Q=0 if t else Q+1;SD^=1
def X():
 global B,W,K,SD,Q
 B,W,K,SD,Q=UN.pop()
def S(d,a,b,ply):
 global ND,AB,SD,Q
 ND+=1
 if ND>=LIM:AB=1;return 0
 if Q>=40:return 0
 key=(B,W,K,SD,Q);e=TT.get(key);tm=e[3]if e else-1
 if e and e[0]>=d:
  s=e[2]
  if e[1]==1 or s>=b and e[1]==2 or s<=a and e[1]==3:return s
 mv=A(d<=0)
 if d<=0 and(not mv or not mv[0][1]):return ev()
 if not mv:return ply-MT
 if d>=3 and not mv[0][1] and ply>0 and b<MT-1000:
  UN.append((B,W,K,SD,Q));SD^=1;Q+=1
  ns=-S(d-3,-b,-b+1,ply+1);X()
  if AB:return 0
  if ns>=b:return b
 sc=[]
 for m,t,ps in mv:
  if m==tm:s=10**9
  elif t:s=10**6+bc(t)*100
  elif m>=1024:s=900000
  elif ply<64 and m==KL[ply]:s=800000
  else:s=HS[SD*1024+(m&1023)]
  sc.append((s,m,t,ps))
 sc.sort(reverse=True);a0=a;best=-MT-1;bm=sc[0][1]
 for i,(_,m,t,ps)in enumerate(sc):
  M((m,t))
  if i==0:s=-S(d-1,-b,-a,ply+1)
  else:
   s=-S(d-1,-a-1,-a,ply+1)
   if a<s<b:s=-S(d-1,-b,-a,ply+1)
  X()
  if AB:return 0
  if s>best:best=s;bm=m
  if s>a:a=s
  if a>=b:
   if not t and ply<64:KL[ply]=m
   if not t and m<1024:HS[SD*1024+(m&1023)]+=d*d
   break
 TT[key]=(d,3 if best<=a0 else 2 if best>=b else 1,best,bm)
 return best
def P(pos,game):
 global B,W,K,SD,Q,ND,LIM,AB,UN,TT
 p=pos.split();B=W=K=0
 for i,ch in enumerate(p[0]):
  if ch in'bB':B|=1<<i
  elif ch in'wW':W|=1<<i
  if ch in'BW':K|=1<<i
 SD=p[1]!='b';Q=int(p[2])
 if len(TT)>1e6:TT.clear()
 mv=A()
 if len(mv)==1:return mv[0]
 LIM=(9000,13000,22000)[(bc(B|W)<=16)+(bc(B|W)<=10)]
 UN=[];ND=0;AB=0
 for d in range(1,60):
  a=-MT-1;cur=mv[0]
  for x in mv:
   M(x);s=-S(d-1,-MT-1,-a,1);X()
   if AB:break
   if s>a:a=s;cur=x
  if AB:break
  mv.remove(cur);mv.insert(0,cur)
 return mv[0]
def post(p,b):
 q=U.Request(E+p,data=json.dumps(b).encode())
 with U.urlopen(q)as r:return json.load(r)
g=post("/game",{})
while g["status"]!="done":
 if g["status"]!="your_move":g=post("/game",{});continue
 legal=g["legal_moves"];mv=legal[0]
 try:
  c=P(g["position"],g["game"])
  if c and c[2]in legal:mv=c[2]
 except:pass
 try:g=post("/move",{"game":g["game"],"move":mv})
 except:g=post("/game",{})
