"""Conventional recalibration of the misspecified independence score on the archived 001A draws.
Platt and isotonic are deliberately chosen: they are NOT FCC-WIT-001B comparators (Dawid-Skene, interaction logistic), so 001B stays blind."""
import numpy as np
from math import log
rng=np.random.default_rng(20261122)
def sample(n):
    y=rng.integers(0,2,n); s=rng.random(n)<.2; e=(rng.random((n,3))<.125)|s[:,None]; return y,(y[:,None]^e).sum(1)
y0,k0=sample(50000); y,k=sample(50000)
ind=np.array([.7**j*.3**(3-j)/(.7**j*.3**(3-j)+.3**j*.7**(3-j)) for j in range(4)])
ex=np.array([.2733050847457627,.125,.875,.7266949152542374])
emp=np.array([(y0[k0==j].sum()+1)/((k0==j).sum()+2) for j in range(4)])
x=np.log(ind/(1-ind)); w=np.zeros(2)
for _ in range(50):
    z=w[0]+w[1]*x[k0]; p=1/(1+np.exp(-z)); X=np.c_[np.ones_like(z),x[k0]]; W=p*(1-p)
    w+=np.linalg.solve(X.T@(X*W[:,None]),X.T@(y0-p))
platt=1/(1+np.exp(-(w[0]+w[1]*x)))
# isotonic: pool adjacent violators on 4 score levels
blk=[[y0[k0==j].mean(),(k0==j).sum(),[j]] for j in range(4)]; i=0
while i<len(blk)-1:
    if blk[i][0]>blk[i+1][0]:
        a,b=blk[i],blk.pop(i+1); blk[i]=[(a[0]*a[1]+b[0]*b[1])/(a[1]+b[1]),a[1]+b[1],a[2]+b[2]]; i=max(i-1,0)
    else: i+=1
iso=np.empty(4)
for v,_,js in blk: iso[js]=v
def met(p):
    z=p[k]; c=np.maximum(z,1-z); wr=(z>=.5)!=y; t=c>=.75
    return np.c_[(z-y)**2,np.where(t,wr,.25)],t.mean()
E={n:met(p) for n,p in dict(exact=ex,empirical=emp,independence=ind,platt=platt,isotonic=iso).items()}
for n,(v,c) in E.items(): print(f'{n:13s} brier {v[:,0].mean():.6f} cost {v[:,1].mean():.5f} coverage {c:.5f}')
print('platt',platt.round(4),'iso',iso.round(4))
for n in ('empirical','independence','platt','isotonic'):
    d=E[n][0]-E['exact'][0]; se=d.std(0,ddof=1)/len(d)**.5; print(f'{n}-exact: brier {d[:,0].mean():+.6f} ±{1.96*se[0]:.6f}; cost {d[:,1].mean():+.5f} ±{1.96*se[1]:.5f}')
