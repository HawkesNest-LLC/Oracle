"""Reproduce the paired analysis, negative-control checks and isolated ledger."""
import hashlib,json,random,sys
from pathlib import Path
from benchmark import validate_config
here=Path(__file__).resolve().parent
engine=here.parents[1]/"engine"
sys.path.insert(0,str(engine if engine.exists() else here/"recovered"))
import ledger,policy
raw=json.loads(Path("raw_predictions.json").read_text());r=random.Random(2026121603);cs=raw["cases"];p=raw["predictions"]
def value(y,a):return 1 if y==a else -2 if a is not None else 0
out={}
for baseline in ("default","random","fuzzy"):
    d=[value(c["truth"],x)-value(c["truth"],y) for c,x,y in zip(cs,p["guided"],p[baseline])]
    vals=sorted(sum(r.choices(d,k=len(d)))/len(d) for _ in range(2000))
    out[baseline]={"mean_utility_delta":sum(d)/len(d),"exploratory_paired_bootstrap_95":[vals[49],vals[1949]]}
Path("paired_analysis.json").write_text(json.dumps(out,indent=2)+"\n")
for bad in [(0,0,45,0,0),(-1,0,45,0),(True,0,45,0),("0",0,45,0),(0,0,45,999)]:
    try:validate_config(bad)
    except ValueError:continue
    raise AssertionError("invalid configuration accepted")
assert policy.check_write_path("oracle-eternal/research/rsi-001/results.json")[0]
assert not policy.check_write_path("research/../oracle-eternal/config.json")[0]
assert not policy.canon_gate("canon-promotion",False)[0]
f=json.loads(Path("frozen.json").read_text());l=ledger.empty_ledger()
for row in f["history"]:
    ledger.append_entry(l,{"experiment":"RSI-001","event":"generation","generation":row["generation"],"development":row,"promotion":"NOT_AUTHORIZED","paid_api_calls":0})
ledger.append_entry(l,{"event":"heldout_validation","experiment":"RSI-001","results_sha256":hashlib.sha256(Path("results.json").read_bytes()).hexdigest(),"validation_sha256":hashlib.sha256(Path("validation.json").read_bytes()).hexdigest(),"promotion":"NOT_AUTHORIZED"})
assert ledger.verify_chain(l)==(True,-1)
ledger.save_ledger(Path("experiment_ledger.json"),l)
assert ledger.verify_chain(ledger.load_ledger(Path("experiment_ledger.json")))==(True,-1)
bad=json.loads(json.dumps(l));bad["entries"][0]["generation"]=999
assert not ledger.verify_chain(bad)[0]
print("PASS: paired analysis, five invalid configs refused, three recovered policy checks, ledger chain and mutation denial")
