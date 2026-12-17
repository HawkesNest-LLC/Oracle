"""OF-EXP-002R: discriminating conformance test for OF-MEM-002 (exploratory, not preregistered, no language model).
Methods share an event feed and nothing else. Ground truth is a dense day-by-day replay, a third representation.
  rolling_summary : keeps the latest approved main-branch value only
  temporal        : the archived OF-EXP-002 rule (approved, main branch, newest valid time, then newest id)
  bitemporal_sql  : conventional SQLite store, valid time + transaction time + superseded_at
  governed        : claim registry with typed correction edges, per OF-MEM-002 s4-s6, and ablations of it"""
import random,sqlite3,json,sys
T=30; CON='CONFLICT'; NONE='NONE'
def make(rng):
    ev=[];i=0
    def add(**k):
        nonlocal i; k.setdefault('approved',True);k.setdefault('branch','main');k.setdefault('target',None);k['id']=i;i+=1;ev.append(k);return k
    days=sorted(rng.sample(range(0,T-8),rng.randint(3,5))); ch=[]
    for d in days: ch.append(add(kind='assert',valid=d,tx=d+rng.choice([0,0,0,rng.randint(1,6)]),value=f'v{i}'))
    for c in ch:
        u=rng.random()
        if u<.35:
            x=add(kind='correct',valid=c['valid'],tx=c['tx']+rng.randint(1,6),value=f'v{i}',target=c['id'])
            if rng.random()<.3: add(kind='correct',valid=c['valid'],tx=x['tx']+rng.randint(1,4),value=f'v{i}',target=x['id'])
        elif u<.5: add(kind='retract',valid=c['valid'],tx=c['tx']+rng.randint(1,6),value=None,target=c['id'])
        elif u<.65: add(kind='assert',valid=c['valid'],tx=c['tx']+rng.randint(0,4),value=f'v{i}')
    for _ in range(4):
        add(kind='assert',valid=rng.randrange(T-6),tx=rng.randrange(T),value=f'v{i}',approved=False)
        add(kind='assert',valid=rng.randrange(T-6),tx=rng.randrange(T),value=f'v{i}',branch='fiction')
    ev.sort(key=lambda e:(e['tx'],e['id'])); return ev
def truth(ev,d,tau):
    # dense replay: per-day cells hold the set of live claims introduced that day
    cell=[{} for _ in range(T+20)]
    for e in ev:
        if e['tx']>tau or not e['approved'] or e['branch']!='main': continue
        if e['target'] is not None: cell[e['valid']].pop(e['target'],None)
        if e['value'] is not None: cell[e['valid']][e['id']]=e['value']
    for x in range(d,-1,-1):
        if cell[x]: return CON if len(cell[x])>1 else next(iter(cell[x].values()))
    return NONE
def rolling_summary(ev,d,tau):
    s=NONE
    for e in ev:
        if e['approved'] and e['branch']=='main' and e['value'] is not None: s=e['value']
    return s
def temporal(ev,d,tau):
    a=[e for e in ev if e['approved'] and e['branch']=='main' and e['valid']<=d and e['value'] is not None]
    return max(a,key=lambda e:(e['valid'],e['id']))['value'] if a else NONE
class SQL:
    def __init__(s,ev):
        s.c=sqlite3.connect(':memory:'); s.c.execute('create table f(id integer primary key,v text,valid int,tx_from int,tx_to int default 999)')
        for e in ev:
            if not e['approved'] or e['branch']!='main': continue
            if e['target'] is not None: s.c.execute('update f set tx_to=? where id=?',(e['tx'],e['target']))
            if e['value'] is not None: s.c.execute('insert into f(id,v,valid,tx_from) values(?,?,?,?)',(e['id'],e['value'],e['valid'],e['tx']))
    def __call__(s,d,tau):
        r=s.c.execute('select v from f where tx_from<=? and tx_to>? and valid=(select max(valid) from f where valid<=? and tx_from<=? and tx_to>?)',(tau,tau,d,tau,tau)).fetchall()
        return NONE if not r else CON if len(r)>1 else r[0][0]
def governed(ev,d,tau,drop=()):
    claims=[];sup={}
    for e in ev:
        if 'txtime' not in drop and e['tx']>tau: continue
        if 'approval' not in drop and not e['approved']: continue
        if 'branch' not in drop and e['branch']!='main': continue
        if e['target'] is not None and 'corrections' not in drop: sup[e['target']]=e['id']
        if e['value'] is not None: claims.append(e)
    live=[c for c in claims if c['id'] not in sup and c['valid']<=d]
    if not live: return NONE
    v=max(c['valid'] for c in live); top=[c for c in live if c['valid']==v]
    if len(top)>1 and 'conflict' not in drop: return CON
    return max(top,key=lambda c:c['id'])['value']
def main(n,seed):
    rng=random.Random(seed); qs=('current','past_day','as_known_then'); per={}
    for h in range(n):
        ev=make(rng); sq=SQL(ev); end=T+15
        q={'current':(end,end),'past_day':(rng.randint(4,T-6),end),'as_known_then':(rng.randint(4,T-6),rng.randint(6,T-4))}
        m={'rolling_summary':lambda d,t:rolling_summary(ev,d,t),'temporal':lambda d,t:temporal(ev,d,t),'bitemporal_sql':sq,'governed':lambda d,t:governed(ev,d,t)}
        for a in ('corrections','txtime','approval','branch','conflict'): m['governed - '+a]=lambda d,t,a=a:governed(ev,d,t,(a,))
        for name,f in m.items():
            for k in qs: per.setdefault(name,{}).setdefault(k,[]).append(f(*q[k])==truth(ev,*q[k]))
    b=random.Random(7); out={}
    for name,r in per.items():
        out[name]={}
        for k,v in r.items():
            bs=sorted(sum(b.choices(v,k=n))/n for _ in range(400)); out[name][k]=[round(sum(v)/n,4),round(bs[10],4),round(bs[389],4)]
    return {'n_histories':n,'seed':seed,'ci':'95% bootstrap over histories','accuracy':out,'governed_vs_sql_disagreements':sum(a!=b for k in qs for a,b in zip(per['governed'][k],per['bitemporal_sql'][k]))}
r=main(2000,20261216); json.dump(r,open('/home/claude/audit/out/of_exp_002r.json','w'),indent=1)
for k,v in r['accuracy'].items(): print(f'{k:24s}',{a:b for a,b in v.items()})
print('governed vs SQL disagreements',r['governed_vs_sql_disagreements'],'of',3*r['n_histories'])
