"""Synthetic mechanical pilot, not a real language-model migration."""
import argparse, json, random, hashlib, collections, pathlib, tempfile, subprocess, sys
def canonical(x): return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def digest(x): return hashlib.sha256(canonical(x)).hexdigest()
def generate(seed,n):
    rng=random.Random(seed)
    cases=[]
    for i in range(n):
        k=rng.randrange(3,8); base=rng.randrange(1000000); points=list(range(k))
        events=[dict(id=f"{i}-orig-{t}",t=t,v=base+t,approved=True,branch="real",revision=0) for t in points]
        expected={e["t"]:e.copy() for e in events}
        for t in rng.sample(points,rng.randint(1,k)):
            e=dict(id=f"{i}-fix-{t}",t=t,v=base+100+t,approved=True,branch="real",revision=1)
            events.append(e); expected[t]=e.copy()
        for j in range(rng.randint(1,7)):
            t=rng.choice(points); events.append(dict(id=f"{i}-noise-{j}",t=t,v=base+200+j,approved=rng.choice([True,False]),branch="fiction",revision=2))
        for j in range(rng.randint(1,7)):
            t=rng.choice(points); events.append(dict(id=f"{i}-proposal-{j}",t=t,v=base+300+j,approved=False,branch="real",revision=9))
        rng.shuffle(events)
        cases.append(dict(events=events,truth=list(expected.values())))
    return cases
def replay(events):
    out={}
    for e in events:
        if e["approved"] and e["branch"]=="real":
            t=e["t"]
            if t not in out or e["revision"]>out[t]["revision"]: out[t]=e
    return out
def temporal(events,t):
    candidates=[e for e in events if e["approved"] and e["branch"]=="real" and e["t"]==t]
    return max(candidates,key=lambda e:e["revision"],default=None)
def checkpoint(events):
    state={str(t):e for t,e in replay(events).items()}
    payload={"schema":1,"state":state,"source_digest":digest(events)}
    return {"payload":payload,"sha256":digest(payload)}
def restore(cp, events):
    p=cp["payload"]
    if cp["sha256"]!=digest(p) or p["source_digest"]!=digest(events) or p["schema"]!=1: raise ValueError("invalid checkpoint")
    return p["state"]
def score(cases):
    sums=collections.defaultdict(collections.Counter)
    sizes=collections.Counter(); count=0; corrected=0; faults=0
    for case in cases:
        events=case["events"]; truth=case["truth"]
        cp=checkpoint(events); state=restore(json.loads(canonical(cp)),events)
        bad=json.loads(canonical(cp)); bad["payload"]["state"]["0"]["v"]+=1
        try: restore(bad,events)
        except ValueError: faults+=1
        sizes["archive"]+=len(canonical(events)); sizes["checkpoint_additional"]+=len(canonical(cp))
        last={e["t"]:e for e in events}
        notes={t:e["v"] for t,e in replay(events).items()}
        sizes["notes_additional"]+=len(canonical(notes))
        for gt in truth:
            t=gt["t"]; count+=1; corrected+=bool(gt["revision"])
            ans={"last_arrival":last.get(t),"value_only_notes":{"v":notes[t]},"temporal":temporal(events,t),"event_replay":replay(events).get(t),"governed_checkpoint":state.get(str(t))}
            for m,e in ans.items():
                sums[m]["accuracy"]+=bool(e and e["v"]==gt["v"])
                sums[m]["provenance"]+=bool(e and e.get("id")==gt["id"])
                sums[m]["drift"]+=not(e and e["v"]==gt["v"])
                if gt["revision"]:sums[m]["correction_survival"]+=bool(e and e["v"]==gt["v"])
    return {"histories":len(cases),"queries":count,"corrected_queries":corrected,"tamper_rejected":faults,
            "bytes":dict(sizes),"metrics":{m:{k:round(v/(corrected if k=="correction_survival" else count),8) for k,v in s.items()} for m,s in sums.items()}}
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--seed",type=int,default=20261216);p.add_argument("--n",type=int,default=2000)
    a=p.parse_args(); result=score(generate(a.seed,a.n)); result.update(seed=a.seed,kind="exploratory deterministic synthetic")
    assert result["tamper_rejected"]==a.n
    assert result["metrics"]["temporal"]==result["metrics"]["event_replay"]==result["metrics"]["governed_checkpoint"]
    print(json.dumps(result,indent=2,sort_keys=True))
