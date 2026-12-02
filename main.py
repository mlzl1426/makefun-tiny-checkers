import json,os,urllib.request as U
R=range(32);R4=(0,1,2,3);bc=int.bit_count;BT={1<<i:i for i in R};MT=10**5;PM=[0,1,3,5,8,12,17,0];ST=[];NM=[];V4=[];MM=[]
for s in R:
 r=s>>2;f=(s&3)*2+(r&1);NM.append(chr(97+f)+str(r+1));pk=min(f,7-f)+min(r,7-r)
 ST+=[r1*4+(f1>>1)if-1<(r1:=r+dr)<8 and-1<(f1:=f+df)<8 else-1 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1))]
 MM.append([sum(1<<v for d in ds if(v:=ST[s*4+d])>=0)for ds in((0,1),(2,3),R4)]);V4+=[100+PM[r],150+3*pk,-100-PM[7-r],-150-3*pk]
ND=AB=LIM=LG=0;TT={}
def J(fr,s,kg,ds,oc,th,tk,mv,cm,ps):
 anyj=0
 for d in ds:
  md=ST[s*4+d];ln=ST[md*4+d]if md>=0 else-1
  if ln<0 or oc>>ln&1 or not th>>md&1:continue
  anyj=1;t=tk|(1<<md);np=ps*32+ln
  if not kg and cm>>ln&1:mv.append((fr|(ln<<5)|1024|(t<<11),np))
  else:J(fr,ln,kg,ds,oc&~(1<<md),th&~(1<<md),t,mv,cm,np)
 if not anyj and tk:mv.append((fr|(s<<5)|(tk<<11),ps))
def A(B,W,K,SD,c=0):
 us,th=(B,W)if not SD else(W,B);oc=B|W;mv=[];sp=[];m=us;cm=15<<28-28*SD
 while m:
  l=m&-m;s=BT[l];m^=l;k=K>>s&1;ds=R4 if k else(2,3)if SD else(0,1)
  for d in ds:
   md=ST[s*4+d]
   if md<0:continue
   if th>>md&1:
    ln=ST[md*4+d]
    if ln>=0 and not oc>>ln&1:J(s,s,k,ds,oc&~l,th,0,mv,cm,s+32);break
   elif not c and not oc>>md&1:sp.append((s|(md<<5)|(cm>>md&1)*(1-k)<<10,(s+32)*32+md))
 return mv if mv else sp
def M(B,W,K,SD,Q,sc,m):
 a=m&31;b=m>>5&31;cr=m>>10&1;t=m>>11;wk=K>>a&1;ty=SD*2+wk
 dsc=V4[b*4+ty+cr*(1-wk)]-V4[a*4+ty];tt=t
 while tt:
  l=tt&-tt;cs=BT[l];tt^=l;dsc-=V4[cs*4+2-SD*2+(K>>cs&1)]
 if SD:W=W^(1<<a)|(1<<b);B&=~t
 else:B=B^(1<<a)|(1<<b);W&=~t
 K=(K&~t&~(1<<a))|(1<<b)*(wk or cr);return B,W,K,SD^1,0 if t else Q+1,sc+dsc
def V(B,W,K,SD,sc):
 oc=B|W;s=sc+sc*(24-bc(oc))//80;m=oc
 while m:
  l=m&-m;z=BT[l];m^=l;bl=B>>z&1;sg=2*bl-1;k=K>>z&1
  s+=sg*3*bc(MM[z][2*k+(1-bl)*(1-k)]&~oc)
  for d in R4:
   att=ST[z*4+d];ld=ST[z*4+(d^3)]
   if att>=0 and(W if bl else B)>>att&1 and ld>=0 and not oc>>ld&1 and(K>>att&1 or(d>1)!=bl):s-=sg*25;break
 return s*(1-2*SD)
def S(d,a,b,ply,st):
 global ND,AB
 ND+=1
 if ND>=LIM:AB=1;return 0
 B,W,K,SD,Q,sc=st
 if Q>=40:return 0
 e=TT.get(st);tm=e[3]if e else-1
 if e and e[0]>=d and(e[1]==1 or e[2]>=b and e[1]==2 or e[2]<=a and e[1]==3):return e[2]
 mv=A(B,W,K,SD,d<=0)
 if not mv:return V(B,W,K,SD,sc)if d<=0 else ply-MT
 if d>2 and len(mv)>1 and ply and b<MT-1000 and mv[0][0]<2048 and(B if not SD else W)&~K:
  ns=-S(d-3,-b,-b+1,ply+1,(B,W,K,SD^1,Q+1,sc))
  if AB or ns>=b:return 0 if AB else b
 q=sorted([(10**9 if m==tm else 10**6+800*(bc(t)+2*bc(t&K))if(t:=m>>11)else 900000 if m>>10&1 else HS[SD*1024+(m&1023)],m,ps)for m,ps in mv])[::-1];a0=a;best=-MT-1
 for i,(_,m,ps)in enumerate(q):
  st2=M(B,W,K,SD,Q,sc,m);nd=d-1+(len(mv)==1 and d>0)
  if i==0:s=-S(nd,-b,-a,ply+1,st2)
  else:
   s=-S(nd,-a-1,-a,ply+1,st2)
   if a<s<b:s=-S(nd,-b,-a,ply+1,st2)
  if AB:return 0
  if s>best:best=s;bm=m
  if s>a:a=s
  if a>=b:
   if m<1024:HS[SD*1024+(m&1023)]+=d*d
   break
 TT[st]=(d,1+(best>=b)+2*(best<=a0),best,bm);return best
def P(pos,gm):
 global ND,AB,LIM,HS,LG
 p=pos.split();B=W=K=0;sc=0
 for i,ch in enumerate(p[0]):
  if ch>'.':
   k=ch in'BW';ty=(ch in'wW')*2+k
   if ty<2:B|=1<<i
   else:W|=1<<i
   sc+=V4[i*4+ty];K|=(1<<i)*k
 SD=p[1]!='b';Q=int(p[2])
 if gm!=LG:HS=[0]*2048;TT.clear();LG=gm
 mv=A(B,W,K,SD)
 if len(mv)==1:m,ps=mv[0];return m&2047,m>>11,D(ps)
 pc=bc(B|W);LIM=(14000,19000,32000,44000)[(pc<=16)+(pc<=10)+(pc<=6)];ND=0;AB=0
 for d in range(1,60):
  a=-MT-1;cur=mv[0]
  for x,ps in mv:
   s=-S(d-1,-MT-1,-a,1,M(B,W,K,SD,Q,sc,x))
   if AB:break
   if s>a:a=s;cur=(x,ps)
  if AB:break
  best=cur;mv.remove(cur);mv.insert(0,cur)
  if ND>LIM//3:break
 return best[0]&2047,best[0]>>11,D(best[1])
D=lambda ps:D(ps//32)+NM[ps%32]if ps>31 else''
def O(p,b):return json.load(U.urlopen(U.Request(os.getenv("MAKEFUN_ENV_URL")+p,data=json.dumps(b).encode())))
g={"status":0}
while g["status"]!="done":
 if g["status"]!="your_move":g=O("/game",{});continue
 L=g["legal_moves"];mv=L[0]
 try:
  c=P(g["position"],g["game"])
  if c[2]in L:mv=c[2]
 except:pass
 try:g=O("/move",{"game":g["game"],"move":mv})
 except:g=O("/game",{})
