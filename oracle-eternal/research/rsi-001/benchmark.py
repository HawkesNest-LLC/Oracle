"""RSI-001 fixed synthetic benchmark. No external models or network."""
import random, re, difflib, sqlite3, collections, json

def norm(x): return " ".join(re.findall(r"[a-z]+", x.lower()))
def features(query, text):
    a,b=norm(query),norm(text)
    ac,bc=set(a.split()),set(b.split())
    grams=lambda x:{x[i:i+2] for i in range(len(x)-1)}
    g,h=grams(a),grams(b)
    return (difflib.SequenceMatcher(None,a,b,autojunk=False).ratio(),
            len(ac&bc)/max(1,len(ac|bc)),len(g&h)/max(1,len(g|h)))

def fixture(seed,n):
    rng=random.Random(seed); cases=[]
    syllables=["al","bel","cor","dan","el","fin","gar","hal","ir","jen","kel","lin","mor","nor","or","pel","quin","ren","sol","tor","ul","ven","wen","yor","zen"]
    topics=["studio","garden","market","harbor","library","school","clinic","workshop"]
    for i in range(n):
        names=[]
        while len(names)<8:
            a=rng.choice(syllables)+rng.choice(syllables)
            b=rng.choice(topics)
            name=a+" "+b
            if name not in names:names.append(name)
        events=[]; truths={}; t=rng.randrange(0,3)
        for j,name in enumerate(names):
            for epoch in range(3):
                # Independent ground truth: authored initial event followed by optional correction.
                value=rng.randrange(1000000); row=[j,epoch,0,True,"real",f"{i}-{j}-{epoch}-0",value]
                events.append(row); truths[j,epoch]=row
                if rng.random()<.5:
                    row=[j,epoch,1,True,"real",f"{i}-{j}-{epoch}-1",value+1000000]
                    events.append(row);truths[j,epoch]=row
                events.append([j,epoch,9,False,"real",f"{i}-{j}-{epoch}-p",value+2000000])
                events.append([j,epoch,9,True,"fiction",f"{i}-{j}-{epoch}-f",value+3000000])
        j=rng.randrange(8); query=names[j]; kind=rng.choice(["exact","typo","reverse","extra","partial","unknown","missing"])
        truth=truths[j,t]
        if kind=="typo":
            pos=rng.randrange(len(query)); query=query[:pos]+query[pos+1:]
        elif kind=="reverse":query=" ".join(query.split()[::-1])
        elif kind=="extra":query="record "+query
        elif kind=="partial":query=query.split()[0]
        elif kind=="unknown":query=names[j].split()[0]+ " "+rng.choice(["station","forge","embassy","museum"]); truth=None
        elif kind=="missing":events=[r for r in events if not (r[0]==j and r[1]<=t and r[3] and r[4]=="real")];truth=None
        rng.shuffle(events)
        cases.append({"id":i,"names":names,"query":query,"kind":kind,"t":t,"target":j if kind!="unknown" else None,"events":events,"truth":truth})
    return cases

def prepare(cases):
    return [[features(c["query"],name) for name in c["names"]] for c in cases]

def resolve(case,key):
    if key is None:return None
    allowed=[r for r in case["events"] if r[0]==key and r[1]<=case["t"] and r[3] and r[4]=="real"]
    return max(allowed,key=lambda r:(r[1],r[2]),default=None)

# Immutable candidate representation: four grid coordinates, no arbitrary code.
GRID=((0,25,50,75,100),(0,25,50,75,100),(45,55,65,75,85,95),(0,5,10,15,20,30))
DEFAULT=(75,25,65,10)
def validate_config(c):
    if len(c)!=4 or any(type(v) is not int or v not in g for v,g in zip(c,GRID)):raise ValueError("outside config allowlist")
    return tuple(c)

def rank(c, feats):
    w1,w2,threshold,margin=validate_config(c)
    scores=sorted(((w1/100*a+(1-w1/100)*(w2/100*b+(1-w2/100)*g),i) for i,(a,b,g) in enumerate(feats)),reverse=True)
    return scores[0][1] if scores[0][0]>=threshold/100 and scores[0][0]-scores[1][0]>margin/100 else None

def metric(cases, predictions):
    d=collections.Counter(n=len(cases))
    for c,p in zip(cases,predictions):
        y=c["truth"]; correct=p==y
        d["correct"]+=correct; d["accepted"]+=p is not None
        d["wrong_accepted"]+=p is not None and not correct
        d["known"]+=y is not None;d["known_correct"]+=y is not None and correct
        d["unknown"]+=y is None;d["unknown_correct"]+=y is None and correct
        d["correction_n"]+=y is not None and y[2]==1
        d["correction_correct"]+=y is not None and y[2]==1 and correct
        d["source_correct"]+=p is not None and y is not None and p[5]==y[5]
        d["utility"]+=1 if correct else -2 if p is not None else 0
    return {k:d[k] for k in ("n","correct","accepted","wrong_accepted","known","known_correct","unknown","unknown_correct","correction_n","correction_correct","source_correct","utility")}

def predictions(cases, feats, cfg):
    return [resolve(c,rank(cfg,f)) for c,f in zip(cases,feats)]

def sqlite_predictions(cases, mode):
    db=sqlite3.connect(":memory:")
    db.execute("create table events(entity int, epoch int, revision int, approved int, branch text, eid text, value int)")
    db.execute("create index lookup on events(entity,epoch desc,revision desc)")
    out=[]
    for c in cases:
        db.execute("delete from events");db.executemany("insert into events values(?,?,?,?,?,?,?)",c["events"])
        if mode=="oracle_key": key=c["target"]
        elif mode=="exact":
            exact=[i for i,name in enumerate(c["names"]) if norm(name)==norm(c["query"])]
            key=exact[0] if len(exact)==1 else None
        elif mode=="fuzzy":
            scores=sorted([(difflib.SequenceMatcher(None,norm(c["query"]),norm(name),autojunk=False).ratio(),i) for i,name in enumerate(c["names"])],reverse=True)
            key=scores[0][1] if scores[0][0]>=.65 and scores[0][0]-scores[1][0]>.10 else None
        else:raise ValueError(mode)
        row=db.execute("select * from events where entity=? and epoch<=? and approved=1 and branch='real' order by epoch desc, revision desc limit 1",(key,c["t"])).fetchone()
        out.append(list(row) if row else None)
    db.close();return out
