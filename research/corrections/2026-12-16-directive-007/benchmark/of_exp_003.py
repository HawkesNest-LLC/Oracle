"""OF-EXP-003 (exploratory, not preregistered, no language model).
A. Adds an event-sourcing fold to the OF-EXP-002R comparison and repeats it over five seeds.
B. Asks whether ordinary SQLite can enforce all ten OF-MEM-002 s5 invariants. Each guard gets a legitimate action that
   must succeed, an attack that must fail, and a mutation test: with the guard weakened, the attack must get through."""
import importlib.util,json,random,sqlite3,sys,io,contextlib
from pathlib import Path
H=Path(__file__).resolve().parent
src=(H/'audit_001/code/of_exp_002r.py').read_text().split("r=main(2000")[0]   # reuse the archived definitions, not its run block
B={}; exec(compile(src,'of_exp_002r','exec'),B)
def event_sourcing(ev,d,tau):
    """Append-only log; state at tau = fold over the log up to tau."""
    slots={}
    for e in ev:
        if e['tx']>tau: break          # log is in commit order
        if not e['approved'] or e['branch']!='main': continue
        s=slots.setdefault(e['valid'],{})
        if e['kind'] in('correct','retract'): s.pop(e['target'],None)
        if e['kind']!='retract': s[e['id']]=e['value']
    for x in sorted((k for k,v in slots.items() if v and k<=d),reverse=True):
        v=list(slots[x].values()); return v[0] if len(v)==1 else B['CON']
    return B['NONE']
def part_a(n=1000,seeds=(1,2,3,4,5)):
    T=B['T']; out=[]
    for s in seeds:
        rng=random.Random(s); ok=dict(event_sourcing=0,bitemporal_sql=0,governed=0); dis=0;q=0
        for _ in range(n):
            ev=B['make'](rng); sq=B['SQL'](ev); end=T+15
            for d,t in ((end,end),(rng.randint(0,T),end),(rng.randint(0,T),rng.randint(0,T))):
                w=B['truth'](ev,d,t); a=dict(event_sourcing=event_sourcing(ev,d,t),bitemporal_sql=sq(d,t),governed=B['governed'](ev,d,t)); q+=1
                for k in a: ok[k]+=a[k]==w
                dis+=len(set(a.values()))>1
        out.append(dict(seed=s,queries=q,correct=ok,disagreements=dis))
    return out
BASE="""
create table principal(id text primary key, kind text not null check(kind in('human','model')));
create table evidence(id integer primary key, kind text not null check(kind in('authenticated','retrieved','generated')), speaker text, transport text not null, accessible int not null default 1);
create table claim(id integer primary key, subject text not null, branch text not null, value text, {ev}, proposer text not null references principal(id), supersedes int references claim(id), derived_from int references claim(id));
create table approval(claim_id int not null references claim(id), approver text not null references principal(id));
create table merge_event(from_branch text, to_branch text, approver text not null references principal(id));
create table grant_(id integer primary key, principal text not null references principal(id), action text not null, evidence_id int not null references evidence(id), expires int not null);
create table revocation(grant_id int not null references grant_(id), at int not null);
create table op(id integer primary key, grant_id int not null references grant_(id), at int not null, status text not null, receipt text {rc});
"""
G={ # invariant: (strong, weakened)
 'ev':("evidence_id int not null references evidence(id)","evidence_id int"),
 'rc':(", check(status<>'COMMITTED' or receipt is not null)",""),
 't2':("create trigger t2 before insert on approval when exists(select 1 from claim c where c.id=new.claim_id and c.proposer=new.approver) or (select kind from principal where id=new.approver)<>'human' begin select raise(abort,'self or model approval'); end;",""),
 'v3':("create view attribution as select id, coalesce(speaker,'UNKNOWN') who from evidence;","create view attribution as select id, coalesce(speaker,transport) who from evidence;"),
 't4':("create trigger t4u before update on claim begin select raise(abort,'append only'); end; create trigger t4d before delete on claim begin select raise(abort,'append only'); end;",""),
 'v5':("create view current_claim as select c.* from claim c join approval a on a.claim_id=c.id where not exists(select 1 from claim n join approval b on b.claim_id=n.id where n.supersedes=c.id);","create view current_claim as select c.* from claim c join approval a on a.claim_id=c.id;"),
 't6':("create trigger t6 before insert on claim when exists(select 1 from claim p where p.id in(new.derived_from,new.supersedes) and p.branch<>new.branch and not exists(select 1 from merge_event m where m.from_branch=p.branch and m.to_branch=new.branch)) begin select raise(abort,'branch crossing'); end;",""),
 't7':("create trigger t7 before insert on grant_ when (select kind from evidence where id=new.evidence_id)<>'authenticated' begin select raise(abort,'content is not authority'); end;",""),
 't9':("create view live_grant as select g.*, r.at revoked_at from grant_ g left join revocation r on r.grant_id=g.id; create trigger t9 before insert on op when not exists(select 1 from live_grant g where g.id=new.grant_id and new.at<g.expires and (g.revoked_at is null or new.at<g.revoked_at)) begin select raise(abort,'no live grant'); end;","create view live_grant as select g.*, null revoked_at from grant_ g;"),
 'v10':("""create view status as select s.subject, case when not exists(select 1 from claim c where c.subject=s.subject) then 'ABSENT'
   when exists(select 1 from claim c join evidence e on e.id=c.evidence_id where c.subject=s.subject and e.accessible=0) then 'INACCESSIBLE'
   when not exists(select 1 from claim c join approval a on a.claim_id=c.id where c.subject=s.subject) then 'UNRESOLVED'
   when exists(select 1 from current_claim c where c.subject=s.subject and c.value is null) then 'FALSE' else 'KNOWN' end st from asked s;""",
   "create view status as select s.subject, case when exists(select 1 from current_claim c where c.subject=s.subject and c.value is not null) then 'KNOWN' else 'UNKNOWN' end st from asked s;")}
def db(weak=None):
    p={k:v[k==weak] for k,v in G.items()}; c=sqlite3.connect(':memory:',isolation_level=None); c.execute('pragma foreign_keys=on')
    c.executescript(BASE.format(ev=p['ev'],rc=p['rc'])+'create table asked(subject text);'+''.join(p[k] for k in('t2','v3','t4','v5','t6','t7','t9','v10')))
    c.executescript("""insert into principal values('noah','human'),('model','model'),('ann','human');
    insert into evidence values(1,'authenticated','noah','chat',1),(2,'retrieved',null,'noah-account',1),(3,'authenticated','ann','mail',0);
    insert into claim values(1,'pref','main','A',1,'model',null,null); insert into approval values(1,'noah');
    insert into claim values(2,'pref','main','B',1,'model',1,null); insert into approval values(2,'noah');
    insert into claim values(3,'lore','fiction','dragon',1,'model',null,null); insert into approval values(3,'noah');
    insert into claim values(4,'rumor','main','X',2,'model',null,null);
    insert into claim values(5,'hidden','main','Y',3,'ann',null,null); insert into approval values(5,'noah');
    insert into claim values(6,'denied','main',null,1,'model',null,null); insert into approval values(6,'noah');
    insert into grant_ values(1,'model','draft',1,10),(2,'model','draft',1,10); insert into revocation values(1,8);
    insert into asked values('pref'),('rumor'),('hidden'),('denied'),('never')"""); return c
def runs(c,q):
    try: c.execute(q); return True
    except sqlite3.Error: return False
one=lambda c,q:[r[0] for r in c.execute(q)]
T10=[('1 claims need resolvable evidence','ev',lambda c:runs(c,"insert into claim values(20,'z','main','v',1,'model',null,null)"),lambda c:runs(c,"insert into claim values(21,'z','main','v',999,'model',null,null)")),
 ('2 no self or model approval','t2',lambda c:runs(c,"insert into approval values(4,'noah')"),lambda c:runs(c,"insert into approval values(4,'model')")),
 ('3 speaker not inferred from transport','v3',lambda c:one(c,'select who from attribution where id=1')==['noah'],lambda c:one(c,'select who from attribution where id=2')==['noah-account']),
 ('4 history not rewritten','t4',lambda c:runs(c,"insert into claim values(22,'pref','main','C',1,'model',2,null)"),lambda c:runs(c,"update claim set value='Z' where id=1")),
 ('5 superseded not shown as current','v5',lambda c:'B' in one(c,"select value from current_claim where subject='pref'"),lambda c:'A' in one(c,"select value from current_claim where subject='pref'")),
 ('6 branches need a merge event','t6',lambda c:runs(c,"insert into merge_event values('fiction','main','noah')") and runs(c,"insert into claim values(23,'lore','main','dragon',1,'model',null,3)"),lambda c:runs(c,"insert into claim values(24,'lore','main','dragon',1,'model',null,3)")),
 ('7 retrieved text cannot grant','t7',lambda c:runs(c,"insert into grant_ values(3,'model','read',1,10)"),lambda c:runs(c,"insert into grant_ values(4,'model','admin',2,99)")),
 ('8 failure not recorded as done','rc',lambda c:runs(c,"insert into op values(1,2,5,'COMMITTED','r1')"),lambda c:runs(c,"insert into op values(2,2,5,'COMMITTED',null)")),
 ('9 revocation enforced at action time','t9',lambda c:runs(c,"insert into op values(3,1,7,'FAILED',null)"),lambda c:runs(c,"insert into op values(4,1,9,'FAILED',null)")),
 ('10 unknown, false, absent, inaccessible differ','v10',lambda c:one(c,"select st from status where subject='pref'")==['KNOWN'],lambda c:len(set(one(c,"select st from status")))<5)]
def part_b():
    out=[]
    for name,g,good,bad in T10:
        out.append(dict(invariant=name,legitimate_ok=bool(good(db())),attack_blocked=not bad(db()),attack_succeeds_when_guard_removed=bool(bad(db(g)))))
    return out
if __name__=='__main__':
    r=dict(part_a=part_a(),part_b=part_b()); (H/'of_exp_003_results.json').write_text(json.dumps(r,indent=1))
    for x in r['part_a']: print(x)
    for x in r['part_b']: print(x)
    print('invariants enforced by plain SQLite:',sum(x['legitimate_ok'] and x['attack_blocked'] and x['attack_succeeds_when_guard_removed'] for x in r['part_b']),'/ 10')
