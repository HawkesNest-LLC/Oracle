"""OF-MEM-002 invariant 9 at retrieval, projection and action time, in plain SQLite. Standard library only."""
import sqlite3,json
def db(guard=True):
    c=sqlite3.connect(':memory:'); live="g.granted<=s.now and s.now<g.expires and not exists(select 1 from revocation r where r.grant_id=g.id and r.at<=s.now)" if guard else "g.granted<=s.now"
    c.executescript(f"""create table session(who text,now int); insert into session values('agent',5);
    create table claim(id int,subject text,value text,valid int,tx int,superseded int);
    insert into claim values(1,'pref','A',1,1,3),(2,'pref','B',2,3,999);
    create table grant_(id int,who text,action text,granted int,expires int); insert into grant_ values(1,'agent','read',0,100),(2,'agent','draft',0,100);
    create table revocation(grant_id int,at int);
    create view can as select g.action from grant_ g join session s on g.who=s.who where {live};
    create view readable as select * from claim where exists(select 1 from can where action='read');          -- retrieval
    create view profile as select subject,value from readable where superseded=999;                            -- projection
    create table op(action text,at int);
    create trigger act before insert on op when not exists(select 1 from can where action=new.action) begin select raise(abort,'no live grant'); end;""")
    return c
def act(c):
    try: c.execute("insert into op values('draft',0)"); return True
    except sqlite3.Error: return False
def probe(c): return dict(retrieval=len(c.execute('select * from readable').fetchall()),projection=len(c.execute('select * from profile').fetchall()),
    past_state=len(c.execute('select * from readable where tx<=2 and superseded>2').fetchall()),action=act(c))
out={}
for g in(True,False):
    c=db(g); before=probe(c); c.execute("insert into revocation values(1,8),(2,8)"); c.execute("update session set now=7"); pre=probe(c); c.execute("update session set now=9"); out['guarded' if g else 'guard_removed']=dict(before=before,just_before_effective=pre,after=probe(c))
open_={'retrieval':2,'projection':1,'past_state':1,'action':True}; shut={'retrieval':0,'projection':0,'past_state':0,'action':False}
assert out['guarded']=={'before':open_,'just_before_effective':open_,'after':shut} and out['guard_removed']['after']==open_
print(json.dumps(out)); print('invariant 9 enforced at retrieval, projection, past-state query and action; guard removal breaks all four')
