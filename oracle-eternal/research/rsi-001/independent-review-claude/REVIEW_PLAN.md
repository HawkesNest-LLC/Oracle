# RSI-001 independent review plan (written before any review run)
Reviewer: Claude. Target: branch research/rsi-001-20261216 @ b39bead. Exploratory review, not confirmatory.
1. Rerun supervisor, holdout, independent_check, finalize; compare bytes and published SHA-256.
2. Trace whether each guided gain came from a neighbour proposal or the random fallback.
3. Check what the fixture measures: does anything other than picking the right entity decide correctness?
4. Sweep the wrong-answer penalty; find where the guided/random ranking flips.
5. Score all 900 grid settings on development data; place both winners.
6. Replicate: 40 fresh dev/holdout seed pairs (dev 900001-900040 n=400; holdout 910001-910040 n=600), 25 search seeds each, 30 evaluations per arm. Primary: mean holdout utility difference guided minus random per pair, 95% bootstrap over the 40 pairs. Secondary: correct and wrong-accepted. Arms: RSI guided (as written), guided without random fallback, random, full grid.
7. Conventional baseline with equal tuning: RapidFuzz scorers with threshold and margin, 30 evaluations on the same development data.
The retired holdout seed is used only for step 1 and step 4.
Decision rule: "guided advantage" only if the interval in step 6 is wholly above zero; "random advantage" only if wholly below.
