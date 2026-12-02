import json,os,urllib.request as U
E=os.getenv("MAKEFUN_ENV_URL")
bc=int.bit_count;BT={1<<i:i for i in range(32)};CRM=[4026531840,15];MT=10**5
ST=[];MM=[[],[],[]];PM=[];PK=[];NM=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);NM.append(chr(97+f)+str(r+1));pm=[0,1,3,6,10,16,24,0][r]+9*(r==0 and f in(2,6));mb=mw=mk=0
 PM.append(pm);PK.append(3*(min(f,7-f)+min(r,7-r))-6)
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,f1=r+dr,f+df;v=r1*4+(f1>>1)if 0<=r1<8 and 0<=f1<8 else-1;ST.append(v)
  if v>=0:
   mk|=1<<v;mb|=1<<v if dr>0 else 0;mw|=1<<v if dr<0 else 0
 for i,vv in enumerate((mb,mw,mk)):MM[i].append(vv)
B=W=K=SD=Q=ND=LIM=AB=0;UN=[];TT={};HS=[0]*2048
def ev():
 sc=0;occ=B|W;no=~occ;m=occ;ub=uw=0
 while m:
  l=m&-m;s=BT[l];m^=l;k=K>>s&1;sg=1 if B>>s&1 else-1;i=s if sg>0 else 31-s
  sc+=sg*(PK[i]if k else PM[i])
  if sg>0:ub|=MM[2*k][s]
  else:uw|=MM[1+k][s]
 mat=100*(bc(B)-bc(W))+200*(bc(B&K)-bc(W&K))
 sc+=mat+2*(bc(ub&no)-bc(uw&no))+int(mat*(24-bc(occ))/80)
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
def A():
 us,th=(B,W)if not SD else(W,B);occ=B|W;mv=[];stp=[];m=us
 while m:
  l=m&-m;s=BT[l];m^=l;k=K>>s&1;d0=2*(SD and not k);d1=1+2*(k or SD)
  for d in range(d0,d1+1):
   md=ST[s*4+d]
   if md>=0 and th>>md&1:
    ln=ST[md*4+d]
    if ln>=0 and not occ>>ln&1:J(s,s,k,d0,d1,occ&~l,th,0,mv,NM[s]);break
  for d in range(d0,d1+1):
   to=ST[s*4+d]
   if to>=0 and not occ>>to&1:stp.append((s|(to<<5)|((not k and CRM[SD]>>to&1)<<10),0,NM[s]+NM[to]))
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
 global ND,AB
 ND+=1
 if ND>=LIM:AB=1;return 0
 if Q>=40:return 0
 mv=A()
 if not mv:return ply-MT
 if d<=0:
  if not mv[0][1]:return ev()
 elif len(mv)==1:d+=1
 key=(B,W,K,SD,Q);e=TT.get(key);tm=e[2]if e else-1
 if e and e[0]>=d and e[1]is not None:return e[1]-(ply if e[1]>MT-1000 else-ply if e[1]<1000-MT else 0)
 sc=[]
 for m,t,ps in mv:
  if m==tm:s=10**9
  elif t:s=10**6+bc(t)*100+bc(t&K)*200
  else:s=HS[SD*1024+(m&1023)]
  sc.append((s,m,t,ps))
 sc.sort(reverse=True);a0=a;best=-MT-1;bm=sc[0][1]
 for i,(_,m,t,ps)in enumerate(sc):
  M((m,t))
  if i==0:s=-S(d-1,-b,-a,ply+1)
  else:
   rd=d-2-(d>5)if d>2 and i>1 and not t and not m>>10&1 else d-1
   s=-S(rd,-a-1,-a,ply+1)
   if a<s<b:s=-S(d-1,-b,-a,ply+1)
  X()
  if AB:return 0
  if s>best:best=s;bm=m
  if s>a:a=s
  if a>=b:
   if not t and not m>>10&1:HS[SD*1024+(m&1023)]+=d*d
   break
 TT[key]=(d,best+(ply if best>MT-1000 else-ply if best<1000-MT else 0)if a0<best<b else None,bm)
 return best
def P(pos,game):
 global B,W,K,SD,Q,ND,LIM,AB,UN,TT,HS
 p=pos.split();B=W=K=0
 for i,ch in enumerate(p[0]):
  if ch in'bB':B|=1<<i
  elif ch in'wW':W|=1<<i
  if ch in'BW':K|=1<<i
 SD=p[1]!='b';Q=int(p[2])
 if len(TT)>2e5:TT.clear()
 mv=A()
 if len(mv)==1:return mv[0]
 LIM=(5000,7500,9999)[(bc(B|W)<=16)+(bc(B|W)<=10)]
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
