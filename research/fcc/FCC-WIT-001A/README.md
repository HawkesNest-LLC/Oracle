# FCC-WIT-001A — Shared-shock witness calibration
Publication authorized by Noah.Physical, 2026-12-13. Research direction: Noah Alexander Hawkes; AI-assisted execution and synthesis: REG. Exploratory synthetic research, not peer reviewed.
Sources: [FCC prospectus](https://github.com/HawkesNest-LLC/Oracle/commit/80e514a9efe3f3fb96f8bcf57c060f515aa39578), [ORACLE-IDB-001](https://github.com/HawkesNest-LLC/Oracle/commit/7c2c4919f634aba3bda66508befc86d95d3538f6).
Equal binary priors; probability q=.2 of all witnesses flipping truth, otherwise independent flips r=.125. For a specific vector with d errors, likelihood = q*I(d=3)+(1-q)*r^d*(1-r)^(3-d). Marginal error .3, pairwise error correlation .583333. Unanimous posterior .7266949153 vs .9270270270 under marginal independence. Split majority posterior .875 vs .7.
50,000 development and 50,000 held-out cases, seed 20261122.
| Method | Brier | Log loss | ECE | Coverage at .75 | Selective risk |
|---|---:|---:|---:|---:|---:|
| Exact joint / latent shock | .175706 | .532836 | .002588 | .25852 | .127186 |
| Empirical calibration | .175712 | .532864 | .002711 | .25852 | .127186 |
| Calibrated majority | .179764 | .545228 | .057250 | 1 | .23496 |
| Beta-binomial | .203248 | .597398 | .110563 | .74148 | .272536 |
| Independence | .212954 | .689916 | .192648 | .74148 | .272536 |
ECE is weighted absolute calibration error by vote count. Rejection cost .25, wrong answer cost 1, correct cost 0. Exact decision cost .21825 vs .26671 for independence. Forced-choice accuracy .76504 for all. Exact Bayes ties the shared-shock method because both use the same calculation; empirical calibration nearly ties. No FCC algorithmic superiority or novelty established.
Limitations: known stationary kernel, synthetic labels, no independent implementation of exact inference, no confidence intervals, adversarial tests, missing-source tests or distribution shift; no real AI witness measurements. H11 supported only against misspecified independence; H12 partial, H03 not separately tested. Binary reduction of IDB-001, not full implementation. Threshold, sample sizes and comparators selected by REG; exploratory, not preregistered. No live deployment verified. No spending or unrelated changes authorized.
Original execution receipt reports Python 3.13.5, NumPy 2.3.5, exit 0, three assertions, no repository writes or paid external jobs at execution time. Original source SHA256 04f210d3e8f70524dddff34eb63e8fda7c69b78b4e6178210e77aafbcfd997cb; results SHA256 c0ec0ea41096fe3b4a93cd5ec374f44e8c1fbc77d5fa245aec4b28845ee9cb7c. Publication authorization is subsequent to execution.
