"""Executable checks of formal statements in papers 002-006."""
import itertools,random
from fractions import Fraction as F
from math import log2
def MI(j):
    px,py={},{}
    for (x,y),p in j.items(): px[x]=px.get(x,0)+p; py[y]=py.get(y,0)+p
    return sum(float(p)*log2(float(p/(px[x]*py[y]))) for (x,y),p in j.items() if p)
# 002 s7 collision
h=[('A','B'),('C','B')]; best=max(sum(d==x[0] for x in h)/2 for d in 'AC'); print('002 s7 best decoder accuracy on collision pair:',best)
# 003 s10 fixtures
fx=[(5,'draft','A',1,'PERMIT'),(5,'publish','A',1,'DENY'),(5,'draft','B',1,'DENY'),(9,'draft','A',1,'DENY'),(11,'draft','A',1,'DENY'),(7,'draft','A',0,'DEFER')]
def conv(t,op,res,rev_known,revoked=8,exp=10):  # ordinary policy engine: scope, expiry, revocation, fail closed
    if op!='draft' or res!='A' or t>=exp: return 'DENY'
    if not rev_known: return 'DEFER'
    return 'DENY' if t>=revoked else 'PERMIT'
sig=lambda *a:'PERMIT'; scope=lambda t,op,res,k:'PERMIT' if op=='draft' and res=='A' and t<10 else 'DENY'
for n,g in (('signature-only',sig),('signature+scope+expiry',scope),('ordinary policy engine',conv)):
    o=[g(*f[:4]) for f in fx]; print(f'003 s10 {n:24s}',o,'match',sum(x==f[4] for x,f in zip(o,fx)),'/6; wrongly permitted',sum(x=='PERMIT'!=f[4] for x,f in zip(o,fx)))
# 004 s4: condition is stated only on B-states of the form M(x). Seek systems meeting it whose trajectories diverge.
# A: states 0,1,2 (phi=id) T_A: 0->1->2->2.  B: states m0,m1,m2,z with phi(z)=1; T_B(m_i)=required image phi, but lands off M's range.
phiA=lambda x:x; TA={0:1,1:2,2:2}; M={0:'m0',1:'m1',2:'m2'}; phiB={'m0':0,'m1':1,'m2':2,'z':1}; TB={'m0':'z','m1':'m2','m2':'m2','z':'m0'}
ok=all(phiB[TB[M[x]]]==phiA(TA[x]) for x in TA) and all(phiB[M[x]]==phiA(x) for x in TA)
xa,xb=0,M[0]; ta,tb=[0],[phiB[xb]]
for _ in range(3): xa=TA[xa]; xb=TB[xb]; ta.append(xa); tb.append(phiB[xb])
print('004 s4 stated one-step condition holds for all x:',ok,'| A',ta,'| B',tb,'| equal:',ta==tb)
# 004 s10 unrolled bound
rng=random.Random(1); bad=0
for _ in range(2000):
    L,e0,H=rng.uniform(0,2),rng.random(),rng.randint(1,12); d=[rng.random() for _ in range(H)]; e=e0
    for k in d: e=L*e+k
    bad+=abs(e-(L**H*e0+sum(L**(H-1-k)*d[k] for k in range(H))))>1e-6*max(1,e)
print('004 s10 unrolled recurrence mismatches:',bad,'/2000')
# 004 s7 (1+TV)/2
bad=0
for _ in range(500):
    P=[rng.random() for _ in range(4)];Q=[rng.random() for _ in range(4)];sp,sq=sum(P),sum(Q);P=[p/sp for p in P];Q=[q/sq for q in Q]
    tv=sum(abs(p-q) for p,q in zip(P,Q))/2; b=max(sum((P[i] if s[i] else Q[i]) for i in range(4))/2 for s in itertools.product((0,1),repeat=4)); bad+=abs(b-(1+tv)/2)>1e-9
print('004 s7 (1+TV)/2 mismatches vs brute force over deciders:',bad,'/500')
# 006 s12: W->E->X->Y, but the renderer also holds pretrained knowledge K that depends on W.
half=F(1,2); j={};jE={};jj={}
for w in (0,1):
  for e in (0,1):           # evidence: W through a 30% noisy channel
    for k in (0,1):         # model prior knowledge: W through a 10% noisy channel
      p=half*(F(7,10) if e==w else F(3,10))*(F(9,10) if k==w else F(1,10)); y=k
      j[(w,y)]=j.get((w,y),0)+p; jE[(w,e)]=jE.get((w,e),0)+p; jj[(w,(e,k))]=jj.get((w,(e,k)),0)+p
print('006 s12 I(W;Y)=%.4f  I(W;E)=%.4f  -> stated inequality violated: %s;  corrected bound I(W;E,K)=%.4f holds: %s'%(MI(j),MI(jE),MI(j)>MI(jE),MI(jj),MI(j)<=MI(jj)))
