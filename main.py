import json,os,sys,urllib.request as U
E=os.environ['MAKEFUN_ENV_URL']
def P(p,b):
 return json.load(U.urlopen(U.Request(E+p,json.dumps(b).encode())))
T=' PNBRQK'
V=(0,-220,-40,0,159,609,-320)
W=b'PPPPPPPPdefbjeegRWU[ZX[RLTPTTPTMJQSRRPPJKRQMNPQKHRNGGMQHPPPPPPPP@C==NBB?OOiGQ`OMSaPcbW`PVV[YXZVTPQXUVYQPLSSVUTSMJLQPQPJK>JJJKGK?A=<=J5GDMUYFFXQKNZHZ]NWMVTUYWVTSSSTVTTPRTVVTRVUTUUSRRRUTNQLMMLNNYWXQYX^]^W^a^`Y_UYWX[WVTPQTSUONOIGLKMIEIFIFJJGJECGHJIEECIJLQPLHHRPN6aVfWTX_NUc^VP[X_b`[QPLVTVUMOMLPOPNKKIOMMLMLIGLPKLLKGFIHMHGHFQ^\\77_eAHS^^^^SQASB[?WYHB]SOKSPDBECICDNDDFE<@HIHOQMDBLSQTXOMRPZU'
D=(0,0,(-21,-19,-12,-8,8,12,19,21),(-11,-9,9,11),(-10,-1,1,10),(-11,-10,-9,-1,1,9,10,11))
D+=(D[5],)
X=Exception
n=0;H=set()
CAP=120000
K0=[0]*20
K1=[0]*20
def F(f):
 q=f.split();b=[7 if i<20 or i>99 or i%10 in(0,9) else 0 for i in range(120)]
 for y,row in enumerate(q[0].split('/')):
  x=0
  for c in row:
   if c in'12345678':x+=int(c)
   else:b[21+y*10+x]=T.index(c.upper())*(1-2*c.islower());x+=1
 e=0 if q[3]=='-' else 21+(8-int(q[3][1]))*10+ord(q[3][0])-97
 return b,e,1 if q[1]=='w' else -1
def G(b,e,s):
 o=[];pr=2 if s>0 else 9;hr=8 if s>0 else 3
 for i in range(21,99):
  v=b[i]
  if v==7 or v*s<=0:continue
  t=abs(v)
  if t==1:
   d=-10*s;j=i+d
   if b[j]==0:
    if j//10==pr:
     for r in(5,4,3,2):o.append((i,j,r))
    else:
     o.append((i,j,0))
     if i//10==hr and b[j+d]==0:o.append((i,j+d,0))
   for k in(i+d-1,i+d+1):
    w=b[k]
    if -7<w*s<0:
     if k//10==pr:
      for r in(5,4,3,2):o.append((i,k,r))
     else:o.append((i,k,0))
    elif k==e:o.append((i,k,0))
  else:
   for d in D[t]:
    j=i+d
    while 1:
     w=b[j]
     if w==0:o.append((i,j,0))
     elif -7<w*s<0:o.append((i,j,0));break
     else:break
     if t==2 or t==6:break
     j+=d
 return o
def M(b,i,j,r,e,s):
 c=b[:];p=b[i];c[i]=0;c[j]=p
 if abs(p)==1:
  if abs(j-i)==20:c[(i+j)//2]=0
  elif j==e:c[j+10*s]=0
  if r:c[j]=r*s
 return c
def A(b,s):
 z=0
 for i in range(21,99):
  v=b[i]
  if v==0 or v==7:continue
  t=abs(v)
  j=(i//10-2)*8+i%10-1
  z+=(V[t]+4*W[(t-1)*64+(j,63-j)[v<0]])*(1,-1)[v<0]
 return z*s
def y(b,i,j):return (i+j)//2 if abs(b[i])==1 and abs(j-i)==20 else 0
def Q(b,e,s,a,be):
 global n
 n+=1
 if n>CAP:raise X
 z=A(b,s)
 if z>=be:return z
 if z>a:a=z
 ms=[m for m in G(b,e,s) if b[m[1]] or m[2]]
 ms.sort(key=lambda m:-(V[abs(b[m[1]])]*10-V[abs(b[m[0]])]))
 for i,j,r in ms:
  if abs(b[j])==6:return 9999
  v=-Q(M(b,i,j,r,e,s),y(b,i,j),-s,-be,-a)
  if v>z:z=v
  if v>a:a=v
  if a>=be:return z
 return z
def S(b,e,s,d,a,be):
 global n
 n+=1
 if n>CAP:raise X
 if d<1:return Q(b,e,s,a,be)
 z=-99999
 ms=G(b,e,s)
 ms.sort(key=lambda m:-((V[abs(b[m[1]])]+320)*10-V[abs(b[m[0]])] if b[m[1]] else 2 if m==K0[d] else 1 if m==K1[d] else 0))
 for i,j,r in ms:
  if abs(b[j])==6:return 9999
  v=-S(M(b,i,j,r,e,s),y(b,i,j),-s,d-1,-be,-a)
  if v>z:z=v
  if v>a:a=v
  if a>=be:
   if b[j]==0:K1[d]=K0[d];K0[d]=(i,j,r)
   break
 return z
def L(b,e,s):
 for m in G(b,e,s):
  c=M(b,*m,e,s)
  if not any(abs(c[k[1]])==6 for k in G(c,y(b,*m[:2]),-s)):return 1
 return 0
def R(b,e,s,ms):
 global n
 t=ms[0];mt=A(b,s)
 for d in range(1,7):
  n=0
  try:
   al=-10**9;ts=-99999;b2=t
   for m in ms:
    i,j,r,u=m
    c=M(b,i,j,r,e,s);e2=y(b,i,j)
    if mt>300 and tuple(c) in H:v=-9000
    else:
     v=-S(c,e2,-s,d-1,-10**9,-al)
     if not L(c,e2,-s):v=99999 if any(abs(c[k[1]])==6 for k in G(c,e2,s)) else 0
    if v>ts:ts=v;b2=m
    if v>al:al=v
   t=b2;ms.remove(t);ms.insert(0,t)
  except X:break
 return t
while 1:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  b,e,s=F(g['fen']);H.add(tuple(b))
  ms=[]
  for u in g['legal_moves']:
   i=(8-int(u[1]))*10+ord(u[0])-76
   j=(8-int(u[3]))*10+ord(u[2])-76
   r=len(u)>4 and' pnbrqk'.index(u[4])
   ms.append((i,j,r,u))
  m=R(b,e,s,ms);H.add(tuple(M(b,*m[:3],e,s)))
  g=P('/move',{'game':g['game'],'move':m[3]})
 print(g['outcome'])
