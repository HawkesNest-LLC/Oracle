"""Protected harness: created after config freeze; synthetic holdout retired after run."""
import argparse,json,hashlib
from pathlib import Path
from benchmark import fixture,prepare,predictions,metric,sqlite_predictions,validate_config
p=argparse.ArgumentParser();p.add_argument("seed",type=int);p.add_argument("--n",type=int,default=600);a=p.parse_args()
assert 1<=a.n<=600
frozen=Path("frozen.json").read_bytes();cfg=json.loads(frozen)
cases=fixture(a.seed,a.n);feats=prepare(cases)
methods={k:predictions(cases,feats,validate_config(cfg[k+"_config"])) for k in ("default","guided","random")}
methods.update({k:sqlite_predictions(cases,k) for k in ("exact","fuzzy","oracle_key")})
results={k:metric(cases,v) for k,v in methods.items()}
out={"holdout_seed":a.seed,"n":a.n,"frozen_sha256":hashlib.sha256(frozen).hexdigest(),"metrics":results,"promotion":"NOT_AUTHORIZED"}
Path("raw_predictions.json").write_text(json.dumps({"cases":cases,"predictions":methods},separators=(",",":")))
print(json.dumps(out,indent=2,sort_keys=True))
