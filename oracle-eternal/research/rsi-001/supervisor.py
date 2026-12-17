"""Configuration-only proposer. Receives development scores, never held-out fixtures."""
import random,json,hashlib,sys,itertools, pathlib
from benchmark import fixture,prepare,predictions,metric,GRID,DEFAULT,validate_config
N=400; GENERATIONS=10; PER_GENERATION=3
def train():
    dev=fixture(2026121601,N); f=prepare(dev)
    score=lambda cfg: metric(dev,predictions(dev,f,cfg))["utility"]
    universe=list(itertools.product(*GRID));rng=random.Random(2026121602)
    fixed=list(universe);rng.shuffle(fixed);fixed=[c for c in fixed if c!=DEFAULT]
    a=b=DEFAULT;sa=sb=score(DEFAULT);seen={a};ledger=[];calls=0
    for gen in range(1,GENERATIONS+1):
        # Guided search proposes nearby configurations; alternate directions and axes.
        near=[]
        for i,g in enumerate(GRID):
            for offset in [-1,1]:
                ix=g.index(a[i])+offset
                if 0<=ix<len(g):
                    x=list(a);x[i]=g[ix];x=tuple(x)
                    if x not in seen:near.append(x)
        rng.shuffle(near)
        batch=near[:PER_GENERATION]
        if len(batch)<PER_GENERATION:
            pool=[c for c in universe if c not in seen and c not in batch]
            batch+=rng.sample(pool,PER_GENERATION-len(batch))
        rs=fixed[(gen-1)*PER_GENERATION:gen*PER_GENERATION]
        trials=[]
        for cfg in batch:
            validate_config(cfg);seen.add(cfg);s=score(cfg);calls+=1;trials.append([cfg,s])
            if s>sa:a,sa=cfg,s
        controls=[]
        for cfg in rs:
            s=score(cfg);calls+=1;controls.append([cfg,s])
            if s>sb:b,sb=cfg,s
        ledger.append({"generation":gen,"guided_trials":trials,"guided_winner":a,"guided_utility":sa,"random_trials":controls,"random_winner":b,"random_utility":sb})
    assert calls==60
    return {"development_seed":2026121601,"development_n":N,"generations":GENERATIONS,"per_generation":PER_GENERATION,"budget_candidate_evaluations_per_arm":30,"default_config":DEFAULT,"guided_config":a,"random_config":b,"initial_utility":score(DEFAULT),"history":ledger,"model_calls":0,"promotion":"NOT_AUTHORIZED"}
if __name__=="__main__": print(json.dumps(train(),indent=2,sort_keys=True))
