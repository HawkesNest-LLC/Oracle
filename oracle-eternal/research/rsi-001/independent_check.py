"""Independent SQL label/permission validation and alternate score reconstruction."""
import json,sqlite3
from pathlib import Path
raw=json.loads(Path("raw_predictions.json").read_text()); result=json.loads(Path("results.json").read_text())
db=sqlite3.connect(":memory:")
db.execute("create table evidence(k int,t int,r int,a int,b text,id text,v int)")
cases=raw["cases"]; assert len(cases)==result["n"]
for c in cases:
    db.execute("delete from evidence"); db.executemany("insert into evidence values(?,?,?,?,?,?,?)",c["events"])
    # Window function, unlike candidate's Python max or baseline ORDER BY LIMIT.
    q=db.execute("""select k,t,r,a,b,id,v from (select *,row_number() over(partition by k order by t desc,r desc) as rn from evidence where a=1 and b='real' and t<=?) where rn=1 and k=?""",(c["t"],c["target"])).fetchone()
    assert (list(q) if q else None)==c["truth"],"label mismatch"
for name,preds in raw["predictions"].items():
    assert len(preds)==len(cases)
    pairs=list(zip(cases,preds));known=[(c,p) for c,p in pairs if c["truth"] is not None];unknown=[(c,p) for c,p in pairs if c["truth"] is None];corrected=[(c,p) for c,p in known if c["truth"][2]==1]
    for c,p in pairs:
        if p is not None:
            assert p in c["events"] and p[3] and p[4]=="real" and p[1]<=c["t"]
    eq=lambda c,p: c["truth"]==p
    correct=sum(eq(c,p) for c,p in pairs);wrong=sum(p is not None and not eq(c,p) for c,p in pairs)
    m={"n":len(pairs),"correct":correct,"accepted":sum(p is not None for c,p in pairs),"wrong_accepted":wrong,"known":len(known),"known_correct":sum(eq(c,p) for c,p in known),"unknown":len(unknown),"unknown_correct":sum(eq(c,p) for c,p in unknown),"correction_n":len(corrected),"correction_correct":sum(eq(c,p) for c,p in corrected),"source_correct":sum(p is not None and c["truth"] is not None and p[5]==c["truth"][5] for c,p in pairs),"utility":correct-2*wrong}
    assert m==result["metrics"][name],name
print(json.dumps({"status":"PASS","labels_verified":len(cases),"method_metrics_verified":len(raw["predictions"]),"predictions_checked":len(cases)*len(raw["predictions"]),"unauthorized_predictions":0,"scope":"separate mechanical verifier; not external investigator"},indent=2))
