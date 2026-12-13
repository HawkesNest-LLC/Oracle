import numpy as np, json, platform, hashlib
from pathlib import Path
from math import comb
q,r=.2,.125
m=q+(1-q)*r
k=np.arange(4)
def kernel(q,r):
 return (1-q)*r**k*(1-r)**(3-k)+q*(k==3)
def post(a): return a[::-1]/(a+a[::-1])
a=kernel(q,r); exact=post(a); naive=post(kernel(0,m))
# moment matched beta-binomial, using known marginal and pairwise error correlation
rho=(q+(1-q)*r*r-m*m)/(m*(1-m)); alpha=m*(1/rho-1); beta=(1-m)*(1/rho-1)
def rising(x,n): return np.prod([x+i for i in range(n)])
bb=post(np.array([rising(alpha,int(j))*rising(beta,3-int(j))/rising(alpha+beta,3) for j in k]))
rng=np.random.default_rng(20261122)
def sample(n):
 y=rng.integers(0,2,n); shock=rng.random(n)<q; e=(rng.random((n,3))<r)|shock[:,None]; return y,(y[:,None]^e).sum(1)
y0,k0=sample(50000); y,x=sample(50000)
fit=np.array([(y0[k0==j].sum()+1)/((k0==j).sum()+2) for j in k])
models={'exact_joint':exact,'latent_shock':post(a),'marginal_independence':naive,'beta_binomial':bb,'empirical_calibration':fit,'majority_calibrated':np.array([1-np.mean((k0>=2)==y0)]*2+[np.mean((k0>=2)==y0)]*2)}
assert np.isclose(sum(comb(3,int(j))*a[j] for j in k),1)
assert np.allclose(exact,1-exact[::-1])
assert np.allclose(exact,models['latent_shock'])
out={}
for name,p in models.items():
 z=p[x]; conf=np.maximum(z,1-z); wrong=(z>=.5)!=y
 rows={}
 for t in [.6,.7,.75,.9]:
  take=conf>=t; rows[str(t)]={'coverage':float(take.mean()),'risk':float(wrong[take].mean()) if take.any() else None,'cost':float(np.mean(np.where(take,wrong,.25)))}
 out[name]={'posterior':p.tolist(),'brier':float(np.mean((z-y)**2)),'logloss':float(-np.mean(y*np.log(z)+(1-y)*np.log1p(-z))),'ece':float(sum(np.mean(x==j)*abs(p[j]-y[x==j].mean()) for j in k)),'selective':rows}
result={'seed':20261122,'train':50000,'test':50000,'q':q,'r':r,'marginal':m,'rho':rho,'observed_rates':[float(y[x==j].mean()) for j in k],'counts':np.bincount(x).tolist(),'models':out,'python':platform.python_version(),'numpy':np.__version__,'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2)); print(json.dumps(result,indent=2))
