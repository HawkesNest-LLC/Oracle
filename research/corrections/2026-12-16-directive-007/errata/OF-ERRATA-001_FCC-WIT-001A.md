# Errata and addendum: FCC-WIT-001A (Publication 001)

Status: DRAFT, not approved, not canon. Date: 2026-12-16. Author and authority: Noah Alexander Hawkes. Drafted by: Claude (Anthropic) under Directive 007. The published v1.0 manuscript is unchanged.

Applies to blob `95ef58141c48ca0094c69b7bab4a71cf4d886682`. All published numbers reproduce. No arithmetic error was found.

## A1. The reversal depends on the kind of dependence (section 2, section 9)
Published: unanimity is less informative than a split majority "under this particular kernel". That is correct.
Add: the effect comes from a shock that makes every witness wrong together. A copying model with the same marginal error (3/10) and pairwise correlation (7/12) does not show it.

| Quantity | Inversion shock | Copying one source |
|---|---:|---:|
| Posterior, unanimous | .7267 | .7475 |
| Posterior, split 2-1 | .8750 | .7000 |
| Cost, exact model | .21719 | .25000 |
| Cost, independence model | .26719 | .25188 |
| Relative gain | 18.7% | 0.7% |

Marginal error and pairwise correlation therefore do not determine the result. RR-CCS-003 recorded the same kind of non-identification earlier (.784 against .744) and should be cited.

## A2. Behavior with more witnesses
Under the published kernel the unanimous posterior falls below one half at 11 witnesses (.4794). State this as a limit on the kernel's realism.

## A3. Missing comparators (section 4)
Exact population values, by enumeration:

| Policy | Cost at .75 |
|---|---:|
| Exact joint | .21719 |
| Always answer with the majority | .23438 |
| Always abstain | .25000 |
| Misspecified independence | .26719 |

The exact-value gain is 18.7% over misspecified independence and 7.3% over always answering. The published 18.17% is the sampled value of the first comparison. At thresholds .60 and .70 the exact and independence models cost the same.

## A4. Conventional recalibration (archived draws, 95% intervals)
Empirical calibration minus exact: Brier +.000006 +/- .000016, cost 0. Isotonic: +.00406 +/- .00042, cost +.0167 +/- .0034. Platt: +.02072 +/- .00091, cost +.0485 +/- .0037. Isotonic and Platt keep the score order, and here the order is wrong.

## A5. Simulation was not necessary
There are four vote counts, so every metric has an exact value. The archived run and REG's replication are both within 1.4 standard errors of those values.

## A6. Prior work to add (section 8)
Dong, Berti-Equille and Srivastava (2009), source dependence in truth discovery, PVLDB 2. Kim, Garg, Peng and Garg (2025), Correlated Errors in Large Language Models, ICML, PMLR 267.
