# Dependency-Aware Synthetic Witness Reliability: Calibration, Correlated Errors, and Justified Abstention

**Noah Alexander Hawkes** | Independent research, Operation Forever / FCC-WIT-001A  
15 December 2026 | Version 1.0 | Exploratory research preprint (not peer reviewed)

## Abstract
Consensus among computational witnesses can overstate evidential strength when errors share a common cause. We examine a three-witness binary observation model with a shared inversion shock and otherwise independent errors. With balanced priors, shock probability 0.2 and conditional independent error probability 0.125, unanimous agreement has posterior correctness 0.726695, compared with 0.927027 under an independence model using the same marginal error rate. In an archived synthetic experiment with 50,000 development and 50,000 held-out observations, exact joint inference achieved Brier score 0.175706 versus 0.212954 for marginal independence. At confidence threshold 0.75, joint inference reduced decision cost from 0.26671 to 0.21825 under the specified rejection cost. Empirical vote-count calibration nearly matched exact inference. These results illustrate the consequences of dependence misspecification, not superiority over correctly specified Bayesian inference or evidence of real-world AI witness reliability.

## 1. Introduction
Auditable reconstruction of historical claims requires separating the number of agreeing reports from the number and quality of independent sources. Multiple agents may inherit the same erroneous document, training signal or upstream summary. Counting such reports as independent evidence can inflate confidence. This study isolates one mechanism in a tractable synthetic setting. The research question is whether accounting for shared error changes calibration and selective decisions even when forced-choice accuracy is unchanged.

## 2. Observation model
Let Y be a binary truth with P(Y=1)=1/2. Draw S independently of Y from Bernoulli(q). If S=1, all three witnesses report the complement of Y. Otherwise each witness independently flips Y with probability r. For a specific ordered report vector with d disagreements relative to Y, its likelihood is

    a(d) = q * I(d=3) + (1-q) * r^d * (1-r)^(3-d).

The probability of d errors is C(3,d)a(d). Marginal error m=q+(1-q)r; pairwise error correlation is [q+(1-q)r^2-m^2]/[m(1-m)]. At q=.2 and r=.125, m=.3 and correlation=7/12.

For k positive votes, Bayes' rule gives P(Y=1|k)=a(3-k)/[a(k)+a(3-k)]. The combinatorial factor cancels. Marginal independence substitutes q=0 and r=m.

| Positive votes | Exact posterior | Independence posterior |
|---:|---:|---:|
|0|.273305|.072973|
|1|.125000|.300000|
|2|.875000|.700000|
|3|.726695|.927027|

Unanimity is less informative than a split majority under this particular kernel because a split excludes the shared inversion event. This ordering is not a universal property of correlated witnesses.

## 3. Methods
The archived Python/NumPy experiment generates 50,000 development and 50,000 held-out cases using seed 20261122. Comparators are exact joint inference, an identically computed latent-shock method, marginal independence, moment-matched beta-binomial inference, empirical vote-count calibration with add-one smoothing, and majority calibration using development accuracy. Exact and beta-binomial models receive true kernel parameters or moments; empirical methods estimate probabilities from development labels. The comparison is exploratory, not preregistered.

Metrics are mean squared probability error (Brier score), natural-log loss, and vote-count-weighted absolute calibration error (ECE). Selective decisions accept the predicted class if confidence is at least threshold t. With wrong-answer loss 1, correct-answer loss 0 and rejection loss .25, the Bayes acceptance threshold is .75 when posterior probabilities are correct. Coverage is the fraction accepted; selective risk is error among accepted cases; total cost includes rejection.

## 4. Results
The following values are transcribed from the archived results, not a newly executed simulation.

| Method | Brier | Log loss | ECE | Coverage at .75 | Selective risk | Cost |
|---|---:|---:|---:|---:|---:|---:|
| Exact joint / latent shock | .175706 | .532836 | .002588 | .25852 | .127186 | .21825 |
| Empirical calibration | .175712 | .532864 | .002711 | .25852 | .127186 | .21825 |
| Calibrated majority | .179764 | .545228 | .057250 | 1 | .23496 | .23496 |
| Beta-binomial | .203248 | .597398 | .110563 | .74148 | .272536 | .26671 |
| Independence | .212954 | .689916 | .192648 | .74148 | .272536 | .26671 |

All methods achieved forced-choice accuracy .76504. The joint model's lower cost relative to independence is .04846 per case (18.17% relative reduction), accompanied by substantially lower coverage. Empirical calibration nearly ties exact inference; the two exact implementations are algebraically identical, not independent replications. At threshold .9, exact inference rejects all cases, whereas independence accepts unanimous reports. These observations demonstrate why accuracy alone is insufficient for evaluating confidence.

## 5. Implications for auditable reconstruction
A reconstruction system should record source ancestry, distinguish copied testimony from independent observations, version its dependence assumptions and retain the reasons for acceptance or abstention. Shared provenance is a candidate indicator of dependence, not a calibrated estimate of error correlation. For autobiographical claims, abstention should prevent unsupported assertions from being promoted into verified identity state. These are design implications, not tested properties of an identity reconstruction system.

## 6. Limitations and future work
The kernel is known, stationary, symmetric and synthetic. No real AI agents, human autobiographical records, missing-source scenarios or adversarial attacks were evaluated. No uncertainty intervals or independent implementation were reported. Empirical calibration benefits from abundant labeled development data. Different dependence structures, class priors, witness reliabilities and rejection costs can change the results. Future work should preregister distribution-shift and unknown-dependence tests, compare strong learned joint models, and evaluate source-provenance interventions on labeled real tasks. This paper does not establish algorithmic novelty, consciousness transfer or identity equivalence. Later FCC-WIT-001B work is outside the scope of this version.

## 7. Reproducibility and provenance
The immutable source snapshot is commit c597f053fdb40f19b62abf2372e1b56bdfede348. Run the archived run.py in a writable copy using Python 3.13.5 and NumPy 2.3.5. It writes results.json; preserve the original before rerunning. The archived receipt reports exit code 0 and three assertions. Its SHA-256 values are reported below, not independently rehashed for this manuscript.

- [Experiment summary](https://github.com/HawkesNest-LLC/Oracle/blob/c597f053fdb40f19b62abf2372e1b56bdfede348/research/fcc/FCC-WIT-001A/README.md)
- [Executable code](https://github.com/HawkesNest-LLC/Oracle/blob/c597f053fdb40f19b62abf2372e1b56bdfede348/research/fcc/FCC-WIT-001A/run.py)
- [Results](https://github.com/HawkesNest-LLC/Oracle/blob/c597f053fdb40f19b62abf2372e1b56bdfede348/research/fcc/FCC-WIT-001A/results.json)
- [Execution receipt](https://github.com/HawkesNest-LLC/Oracle/blob/c597f053fdb40f19b62abf2372e1b56bdfede348/research/fcc/FCC-WIT-001A/receipt.json)
- Code SHA-256: 04f210d3e8f70524dddff34eb63e8fda7c69b78b4e6178210e77aafbcfd997cb
- Results SHA-256: c0ec0ea41096fe3b4a93cd5ec374f44e8c1fbc77d5fa245aec4b28845ee9cb7c

## 8. Related work
The study uses established Bayesian inference, proper scoring rules and reject-option decision theory. Its contribution is a documented illustrative application to synthetic witness aggregation and provenance-aware reconstruction, rather than a new general statistical theorem. A comprehensive novelty review remains outstanding.

- Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. Monthly Weather Review, 78, 1–3.
- Chow, C. K. (1970). On optimum recognition error and reject tradeoff. IEEE Transactions on Information Theory, 16, 41–46.
- Dawid, A. P., & Skene, A. M. (1979). Maximum likelihood estimation of observer error-rates using the EM algorithm. Applied Statistics, 28, 20–28.
- Gneiting, T., & Raftery, A. E. (2007). Strictly proper scoring rules, prediction, and estimation. Journal of the American Statistical Association, 102, 359–378.
- Hawkes, N. A. (2026). [FCC research prospectus](https://github.com/HawkesNest-LLC/Oracle/commit/80e514a9efe3f3fb96f8bcf57c060f515aa39578).
- Hawkes, N. A. (2026). [ORACLE-IDB-001 predecessor](https://github.com/HawkesNest-LLC/Oracle/commit/7c2c4919f634aba3bda66508befc86d95d3538f6).

## 9. Conclusion
Under the specified shared-shock model, unanimous agreement can be less reliable than a split majority, and misspecified independence can yield poorly calibrated confidence and costly acceptance decisions. Auditable witness systems should make dependence assumptions explicit and test them rather than treating repeated agreement as independent verification.

## Contributions and disclosure
Noah Alexander Hawkes directed the research and authorized public dissemination. REG (ChatGPT) assisted experimental design, execution and synthesis in the archived study and drafted this manuscript from the archived materials. This version reports existing results; no new execution or independent replication is claimed. No human-subject data are included. The original execution receipt reports no paid external jobs. Suggested citation: Hawkes, N. A. (2026). Dependency-Aware Synthetic Witness Reliability: Calibration, Correlated Errors, and Justified Abstention. FCC-WIT-001A, version 1.0, GitHub research preprint.
