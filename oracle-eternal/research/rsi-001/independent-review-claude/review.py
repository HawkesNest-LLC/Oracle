"""RSI-001 review, steps 2-7 of REVIEW_PLAN.md. Uses the archived benchmark.py unmodified."""
import sys,json,random,itertools,collections,math
import numpy as np
from pathlib import Path
from rapidfuzz import fuzz,distance
H=Path(__file__).resolve().parent; A=H.parent; sys.path.insert(0,str(A))
import benchmark as B
U=list(itertools.product(*B.GRID)); IDX={c:i for i,c in enumerate(U)}
def outcome(cases): # result if entity k is chosen (+1 right, 2 wrong accepted, 0 abstain on a known case); last column = choose nothing
    O=np.zeros((len(cases),9),int)
    for i,c in enumerate(cases):
        for k in range(9):
            p=B.resolve(c,k) if k<8 else None
            O[i,k]=1 if p==c['truth'] else 2 if p is not None else 0
    return O
def pick(S,th,mg):
    o=np.argsort(S,1,kind='stable'); n=np.arange(len(S)); a,b=S[n,o[:,-1]],S[n,o[:,-2]]
    return np.where((a>=th/100)&(a-b>mg/100),o[:,-1],8)
def table(cases,F):
    O=outcome(cases); n=np.arange(len(cases)); R=np.zeros((len(U),2),int); cache={}
    for j,(w1,w2,t,m) in enumerate(U):
        if (w1,w2) not in cache:
            a,b,g=F[:,:,0],F[:,:,1],F[:,:,2]; cache[w1,w2]=w1/100*a+(1-w1/100)*(w2/100*b+(1-w2/100)*g)
        x=O[n,pick(cache[w1,w2],t,m)]; R[j]=((x==1).sum(),(x==2).sum())
    return R
util=lambda R,lam=2: R[...,0]-lam*R[...,1]
def search(u,seed,fallback=True):
    rng=random.Random(seed); fixed=list(U); rng.shuffle(fixed); fixed=[c for c in fixed if c!=B.DEFAULT]; a=b=B.DEFAULT; seen={a}; trace=[]
    for gen in range(1,11):
        near=[]
        for i,g in enumerate(B.GRID):
            for d in(-1,1):
                ix=g.index(a[i])+d
                if 0<=ix<len(g):
                    x=list(a);x[i]=g[ix];x=tuple(x)
                    if x not in seen: near.append(x)
        rng.shuffle(near); batch=near[:3]; src=['neighbour']*len(batch)
        if len(batch)<3 and fallback:
            e=rng.sample([c for c in U if c not in seen and c not in batch],3-len(batch)); batch+=e; src+=['random fallback']*len(e)
        for c,s in zip(batch,src):
            seen.add(c)
            if u[IDX[c]]>u[IDX[a]]: trace.append((gen,s,c,int(u[IDX[c]]))); a=c
        for c in fixed[(gen-1)*3:gen*3]:
            if u[IDX[c]]>u[IDX[b]]: b=c
    return a,b,trace
def load(seed,n): c=B.fixture(seed,n); return c,np.array(B.prepare(c))
out={}
dev,F=load(2026121601,400); D=table(dev,F); u=util(D); fr=json.loads((A/'frozen.json').read_text())
assert all(u[IDX[tuple(c)]]==s for h in fr['history'] for c,s in h['guided_trials']+h['random_trials']); print('table matches all 60 archived development scores')
g,r,tr=search(u,2026121602); assert list(g)==fr['guided_config'] and list(r)==fr['random_config']
print('STEP2 archived guided improvements:',*tr,sep='\n   ')
o=np.sort(u)[::-1]; best=U[int(u.argmax())]
print('STEP5 dev optimum',best,int(u.max()),'| guided rank',int((u>u[IDX[g]]).sum())+1,'| random rank',int((u>u[IDX[r]]).sum())+1,'of 900; distinct settings',len({(a,0 if a==100 else b,c,d) for a,b,c,d in U}))
kinds=collections.Counter(c['kind'] for c in dev)
raw=json.loads((A/'raw_predictions.json').read_text()); cs=raw['cases']
print('STEP3'); viol=0;n=0
for m,P in raw['predictions'].items():
    for c,p in zip(cs,P):
        if c['truth'] is None or p is None: continue
        n+=1; viol+=(p==c['truth'])!=(int(p[5].split('-')[1])==c['target'])
print('   accepted answers to known cases where right entity and right answer disagree:',viol,'of',n)
for m in('default','guided','random'):
    t=collections.defaultdict(lambda:[0,0,0])
    for c,p in zip(cs,raw['predictions'][m]): x=t[c['kind']]; x[0]+=1; x[1]+=p==c['truth']; x[2]+=p is not None and p!=c['truth']
    print('   ',m,{k:f'{v[1]}/{v[0]} wrong {v[2]}' for k,v in sorted(t.items())})
    kn=[(c,p) for c,p in zip(cs,raw['predictions'][m]) if c['truth']]; f=lambda q:(sum(p==c['truth'] for c,p in kn if c['truth'][2]==q),sum(c['truth'][2]==q for c,p in kn)); print('      corrected %d/%d, uncorrected %d/%d'%(*f(1),*f(0)))
amb=sum(sum(nm.split()[0]==c['names'][c['target']].split()[0] for nm in c['names'])>1 for c in cs if c['kind']=='partial'); print('   partial-name cases with two matching entities:',amb,'of',sum(c['kind']=='partial' for c in cs))
R=json.loads((A/'results.json').read_text())['metrics']; gm,rm=R['guided'],R['random']
print('STEP4 penalty sweep',{l:(gm['correct']-l*gm['wrong_accepted'],rm['correct']-l*rm['wrong_accepted']) for l in(0,1,2,2.2,3,5,10)},'flip at',(rm['correct']-gm['correct'])/(rm['wrong_accepted']-gm['wrong_accepted']))
SC={'ratio':fuzz.ratio,'token_sort':fuzz.token_sort_ratio,'token_set':fuzz.token_set_ratio,'WRatio':fuzz.WRatio,'partial':fuzz.partial_ratio,'jaro_winkler':lambda a,b,**k:100*distance.JaroWinkler.similarity(a,b)}
CU=[(s,t,m) for s in SC for t in range(45,100,5) for m in(0,5,10,15,20,30)]
def ctable(cases):
    O=outcome(cases); n=np.arange(len(cases)); S={s:np.array([[f(B.norm(c['query']),B.norm(x))/100 for x in c['names']] for c in cases]) for s,f in SC.items()}
    X=[O[n,pick(S[s],t,m)] for s,t,m in CU]; return np.array([[(x==1).sum(),(x==2).sum()] for x in X])
rows=[];fallback_share=[];bestc=collections.Counter()
for k in range(1,41):
    dc,dF=load(900000+k,400); hc,hF=load(910000+k,600); d,h=util(table(dc,dF)),table(hc,hF); cd,ch=util(ctable(dc)),ctable(hc); acc=collections.defaultdict(list)
    for s in range(25):
        seed=k*1000+s; g,r,tr=search(d,seed); g2,_,_=search(d,seed,False); rr=random.Random(seed+5); cc=max(rr.sample(range(len(CU)),30),key=lambda i:cd[i])
        fallback_share.append(any(x[1]!='neighbour' for x in tr)); bestc[CU[cc][0]]+=1
        for nme,v in(('guided',h[IDX[g]]),('guided_no_fallback',h[IDX[g2]]),('random',h[IDX[r]]),('conventional_tuned',ch[cc])): acc[nme].append(v)
    acc['default'].append(h[IDX[B.DEFAULT]]); acc['full_grid'].append(h[int(d.argmax())]); acc['conventional_full_grid'].append(ch[int(cd.argmax())])
    rows.append({a:np.mean(v,0).tolist() for a,v in acc.items()})
M={a:np.array([x[a] for x in rows]) for a in rows[0]}; b=np.random.default_rng(7); I=b.integers(0,40,(10000,40))
print('STEP6/7 mean over 40 fresh pairs (600 holdout cases): correct, wrong accepted, utility')
for a,v in M.items(): print(f'   {a:24s}{v[:,0].mean():7.1f}{v[:,1].mean():6.1f}{util(v).mean():8.1f}'); out[a]=[v[:,0].mean(),v[:,1].mean(),util(v).mean()]
for a,c in(('guided','random'),('guided_no_fallback','random'),('guided','default'),('random','conventional_tuned'),('full_grid','conventional_full_grid')):
    for lam in((2,1,5) if a=='guided' and c=='random' else (2,)):
        x=util(M[a],lam)-util(M[c],lam); q=np.quantile(x[I].mean(1),[.025,.975]); print(f'   {a} - {c} (penalty {lam}): {x.mean():+.2f} [{q[0]:+.2f}, {q[1]:+.2f}]'); out[f'{a}-{c}@{lam}']=[x.mean(),*q]
print('   searches where a random fallback produced an improvement: %.1f%%'%(100*np.mean(fallback_share)),'| conventional scorer chosen',dict(bestc))
(H/'review_results.json').write_text(json.dumps(out,indent=1))
