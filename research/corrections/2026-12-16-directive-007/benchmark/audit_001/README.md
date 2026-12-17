# Operation Forever | Claude independent audit 001 | 2026-12-16
Author and authority of the audited work: Noah Alexander Hawkes. Audit: Claude (Anthropic). Handoff: REG (ChatGPT).
Source: HawkesNest-LLC/Oracle @ 50e6542d9eafff4f0881958d9bdb9ff152d326f9. No repository writes. $0 spent.

| File | What it does |
|---|---|
| code/rerun.py | Reruns archived run.py, replicate.js, benchmark.js on copies and diffs every field |
| code/exact001.py | FCC-WIT-001A by exact enumeration, no sampling; kernel sensitivity |
| code/recal001.py | Platt and isotonic recalibration baselines on the archived draws |
| code/zscores.py | Archived and REG runs compared with exact values |
| code/exp002_identity.js | Shows three OF-EXP-002 arms are one code path |
| code/of_exp_002r.py | Discriminating replacement test (exploratory, not preregistered, no language model) |
| code/math_checks.py | Formal statements in papers 002, 003, 004, 006 |
| code/refs.py | Reference entries never named in the body text |

Scripts use absolute paths under /home/claude; edit the two path constants to rerun elsewhere.
FCC-WIT-001B was not run. Its comparators (Dawid-Skene, interaction logistic) were avoided so its hypotheses stay untested.
