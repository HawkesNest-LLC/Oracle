# RSI-001 independent scientific review
Reviewer: Claude (Anthropic), for Noah.Physical. Date: 2026-12-16. Target: `research/rsi-001-20261216` at `b39bead`.
Review status: an AI review, not human peer review. The plan was written before the runs (`REVIEW_PLAN.md`, SHA-256 16f187b5abd9bb2403df7ef1c496409ee20305c8790e0da148acc6ccb92d34af).

**Verdict: reproducible and honestly reported. Accept as an exploratory negative result. Do not promote. It does not test recursion or historical reconstruction.**

## 1. Reproduction
Supervisor, holdout, checker and finalizer were rerun on Python 3.13. All five JSON outputs match byte for byte. `raw_predictions.json`, `policy.py`, `ledger.py` and every script match the published SHA-256 values.

## 2. Findings
| # | Severity | Finding |
|---|---|---|
| 1 | Major | **The benchmark measures name matching only.** Every method gets the same deterministic time, approval and branch filter. In 1,894 accepted answers to known cases, picking the right name and getting the right fact never differed. The "corrected facts" column (133 to 204) therefore does not show better correction handling. "Historical reconstruction" should read "entity-name resolution". |
| 2 | Major | **Conventional matching was not tuned.** The fuzzy baseline had fixed settings while both search arms had 30 tuning evaluations. With equal tuning, RapidFuzz scorers win clearly (section 3). |
| 3 | Major | **The guided arm is not purely feedback-guided.** When its neighbours run out, it draws random settings. The improvement at generation 8 (344 to 351) came from a random draw, and the final setting grew from it. Across fresh runs, 23.8% of searches had an improvement from a random draw. Without the fallback, guided search loses to random. |
| 4 | Moderate | **The ranking depends on the chosen penalty.** On the archived holdout, random leads while a wrong answer costs less than 2.2 and guided leads above it. The chosen cost was 2. |
| 5 | Moderate | **One seed.** The archived difference of one utility point carries no information about which search is better. The README says this. |
| 6 | Moderate | **The starting setting was weak.** It solved 0 of 98 partial names and 0 of 69 reversed names. The large gain over it shows room for tuning, not a strong method. |
| 7 | Minor | "Zero unauthorized predictions" is guaranteed by the shared filter, so it is a code check and not evidence about governance. |
| 8 | Minor | Freeze-before-holdout order is reported, not provable. All files reached GitHub within 51 seconds, after the run. |
| 9 | Minor | The 900-point grid has 756 distinct settings, because one weight is unused when the other is 100. |
| 10 | Wording | Nothing is recursive: the search procedure never changes. The README says so. The title "Operation Recursion / RSI" will still mislead. |

## 3. Replication on fresh seeds
40 new development and holdout pairs, 25 searches each, 30 evaluations per arm. Means per 600 holdout cases:

| Method | Correct | Wrong accepted | Utility |
|---|---:|---:|---:|
| Default | 423.8 | 2.8 | 418.1 |
| Guided, no random fallback | 538.2 | 1.8 | 534.7 |
| Random search | 551.2 | 3.4 | 544.4 |
| Guided, as published | 550.7 | 2.5 | 545.7 |
| All 900 settings tried | 589.4 | 3.2 | 582.9 |
| Conventional matcher, 30 evaluations | 589.9 | 1.4 | 587.0 |
| Conventional matcher, all settings | 597.3 | 0.6 | 596.2 |

Utility differences with 95% bootstrap intervals over the 40 pairs:
- Guided minus random: **+1.30 [-2.22, +4.93]**. No advantage by the preset rule.
- Guided without fallback minus random: -9.70 [-15.74, -3.88].
- Guided minus default: +127.62 [+123.04, +132.42]. Tuning does help.
- Random minus conventional, equal budget: -42.58 [-45.19, -40.04].
- Not in the plan, so treat as a lead only: at a penalty of 5, guided minus random is +4.08 [+0.55, +7.80]. Guided accepts slightly fewer wrong answers.

**Caveat on the conventional arm:** the reviewer had seen the noise types before choosing scorers, and `token_set` suits partial and extra words. Its setting list is also smaller (462). It shows that a standard tool suffices here, not that it would win elsewhere.

## 4. What is sound
Retained negative result, equal candidate budgets, inert bounded settings, shared evidence, a privileged reference labeled as such, a retired holdout seed, and no promotion. Random search is a recognized baseline for this kind of tuning (Bergstra and Bengio, 2012) and should be cited.

## 5. Required before any stronger claim
1. Retitle: "bounded configuration search for entity-name resolution".
2. Remove or relabel the corrected-facts column.
3. Tune conventional matchers with the same budget.
4. Report guided search with and without its random fallback.
5. Fix the penalty from a stated use case, and show a penalty sweep.
6. Preregister new seeds with a public timestamp before running. Retire seeds 900001-900040 and 910001-910040 as well.
7. To study self-improvement, let the improvement procedure itself change, and compare later rounds with earlier ones on new task families. RSI-001 does not attempt this.

## 6. Disposition
Negative result preserved. Promotion: not recommended. No claim about recursion, consciousness or identity follows from this work.
