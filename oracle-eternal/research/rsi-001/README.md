# OPERATION RECURSION | RSI-001
Research direction: Noah Alexander Hawkes (Noah.Physical). AI-assisted implementation and execution: REG. 2026-12-16 Central. Exploratory, review-only, not peer reviewed.

## Question
Does a bounded feedback-guided retrieval configuration search improve held-out historical reconstruction beyond a fixed starting configuration and an equal-budget nonadaptive random search? This is a parameter-optimization pilot, not self-modifying code, learning model weights, proven recursive capability, or production deployment.

## Recovery before creation
- Public source baseline: HawkesNest-LLC/Oracle@50e6542d9eafff4f0881958d9bdb9ff152d326f9. Retrieved oracle-eternal README, config, queue, engine, policy and ledger. First Light's model path is unconfigured and zero-dollar budget remains unchanged. Reused exact recovered policy and ledger logic in local validation, not the production state or workflow.
- OF-EXP-002 benchmark.js and results.json retrieved from the same pinned revision; rerun matched parsed archived JSON. Three comparators share logic, so do not treat result as evidence of superiority.
- RR-CCS-003 verification receipt: adaptive strategy lost to always-retrieve in the separate kit. Frontier pilot commit 588138cce04a7884d0904c5055935a42399901c5 also tied equivalent replay. Claude's later independent audit was reported by Noah, not accessed or rerun here; IB-EXP-001 answer key was not retrieved.
- Publication 002 provides the research motivation, not validation.

## Frozen design
400 synthetic development histories and 600 separately generated holdout histories; noisy entity names, reordered words, partial names, unknown entities and unavailable evidence; time-indexed corrections, unapproved proposals and fiction branch distractors. Each case has eight candidate entities and three epochs. Target labels generated from authored event construction, independently checked with SQLite window functions. Candidate config is four integer coordinates from a finite grid: string similarity mix, token versus bigram mix, confidence threshold and margin. No candidate code, network/model calls, write privilege or approval changes. Ten generations, exactly three proposals per generation per search arm; same 30-evaluation budget plus shared default evaluation. Guided coordinate search only sees development scores; random search samples a shuffled fixed grid. Freeze configurations before holdout seed is generated. Holdout used once for reporting and then repeated with identical seed solely to verify reproducibility. Retire this public seed for any future confirmatory test.

Methods: fixed default (same candidate family), adaptive guided, equal-budget random search, SQLite exact-name lookup, SQLite conventional fuzzy matching, and an oracle-key SQLite reference (given target key; not a fair matched-input competitor). All methods use the same visible evidence, except the privileged key reference. Mandatory branch/approval/time filters shared by all approaches. Utility = correct count - 2 * wrong accepted count. Abstention on known cases scores zero; justified abstention scores one. This scoring is an investigator-selected preference, not a universal utility function.

## Results (600 holdout cases, 438 answerable, 218 corrected)
| Method | Exact correct | Wrong accepted | Corrected facts | Utility |
| --- | ---: | ---: | ---: | ---: |
| Default | 430 | 2 | 133 | 426 |
| SQL exact | 251 | 0 | 47 | 251 |
| SQL fuzzy | 408 | 23 | 133 | 362 |
| Guided | 567 | 1 | 204 | 565 |
| Random tuned | 578 | 6 | 209 | 566 |
| Oracle-key SQL (privileged) | 600 | 0 | 218 | 600 |

Guided tuning improved relative to the initial config (71.67% to 94.50% correct), but equal-budget random tuning attained 96.33% and slightly higher specified utility. Guided made fewer wrong accepted answers (1 vs 6). No demonstrated advantage of feedback-guided search over equally funded random search; no strong claim from a one-seed exploratory pilot. Development utility guided 296 -> 370, random 296 -> 380. Pairwise exploratory bootstrap summaries are in paired_analysis.json.

Separate mechanical verifier: independently reconstructs the truth from SQL window queries, checks all 3,600 predictions for policy-compatible source rows, and independently reconstructs all six method metrics. Zero unauthorized predictions on these synthetic cases. Not an independent scientist; no real credentials or malicious approval forgery tested. Protected code hashes unchanged. Recovered ORACLE ledger used to record 10 rounds and held-out validation; hash chain verified, deliberately modified entry rejected. Five invalid candidate configurations rejected. Production governance, evaluator and authorization files unchanged.

## Reproduce
Python 3.12.16 (stdlib only), Node v24.24.0 for historical rerun. From this directory:
1. python supervisor.py > frozen.json
2. python holdout.py 225700524408969 > results.json
3. python independent_check.py > validation.json
4. python finalize.py (reproduce paired analysis and ledger using the original engine modules)
Compare with committed results, freeze and validation. Raw predictions are generated locally by holdout.py, not stored in Git. Do not reuse the retired holdout for selection.

## Limits and disposition
Synthetic fixture family, one development/holdout seed, narrow retrieval parameters, no LLM, no neural training, no alteration to improvement algorithm, no external independent review, resource cost not fully characterized beyond equal candidate counts and execution limits. Candidate outputs are inert parameter vectors; no arbitrary or self-modifying code runs. Independent validation is mechanical separation, not proof of independent investigator review. No actual deployment or human promotion. The objective of improving the improvement method is NOT demonstrated. Recommend no automatic promotion; obtain Claude review and preregister new disjoint seeds, evaluate strong tuned conventional retrieval and repeated equal-budget strategies before drawing stronger conclusions.
