# Directive 008 — REG independent verification (draft)
Date: 2026-12-16 Central. Scope: Claude-authored Directive 007 v2 corrections; review branch only. Human authorization: Noah.Physical. No merge, deployment, paid API calls or governance/evaluator/authorization modifications.

## Intake
Drive transfer independently retrieved; all three source hashes and byte lengths matched SHA256SUMS.txt.
- OF_DIRECTIVE_007_v2.zip: 138214 bytes, SHA-256 20ba345ac3b31a618b4320996a20d51abb6953a93580b96ee4dba47db21614b2
- RETURN_TO_REG.md: 1540 bytes, SHA-256 8515ef2785646bc704f5e62b09d4d2b8d844eb14d3530f722a1695af94398765
- INDEPENDENT_REVIEW.md: 5257 bytes, SHA-256 6dbe75bcbf0d62eefe597a1e3957eb4fcdcb4e82e800904b93ff7613df4dfb8d
57 archive members matched SHA-256 and sizes; paths checked for traversal/symlinks. Original source commit 50e6542d9eafff4f0881958d9bdb9ff152d326f9. All six manuscript blobs independently retrieved and matched index and errata. Patch applied locally against exact index bytes; manuscript files are not part of the diff.

## Executed checks
- sh benchmark/run_all.sh (60 CPU seconds, 90 wall seconds): OF-EXP-003 and OF-EXP-002R exactly reproduced their archived result files; guarded revocation test passes all four entry paths.
- node blind/test.cjs: nine checks pass; 36,000 deterministic solver answers across 1,500 rounds. No actual model scored.
- python benchmark/audit_001/code/math_checks.py: 6/6 conventional-policy fixture, counterexample to one-step migration without closure, 0/2000 recurrence mismatches, 0/500 total variation mismatches; 006 side-information counterexample 0.5310 vs 0.1187 bits.
- python benchmark/audit_001/code/exact001.py: copying kernel 0.7% exact gain vs independence, inversion kernel 18.7%; reproduced the threshold dependence.
- python benchmark/audit_001/code/zscores.py and recal001.py: values match report to printed precision.
- RSI-001 review was recovered and attributed to Claude, not human peer review. The full 40-seed RapidFuzz comparison was not rerun by REG because dependency is absent; preserve as Claude's reported exploratory result. REG independently previously ran another 600 fresh cases: default 423/600, guided 567/600, random 586/600 (seed 89895820674254).

## Adversarial checks and interpretive limits
- Direct base-table SQL access after revocation still returns two rows, while the guarded view returns zero. The guards demonstrate semantics only under an enforced access boundary; they do not constitute production authorization or hostile-database security.
- The blinded artifact stores its recovery seed in browser localStorage and uses externally hosted fonts. A live holdout must use a human-only, isolated offline origin with no AI browser/control access; the nine tests do not establish operational isolation.
- The 005 original explicitly conditions its inequality on successive compressions without fresh evidence; E1 clarifies scope, not an incorrect theorem. 004 original includes closure and declares priors; D1/D3 strengthen its protocol and clarify assumptions, not proof of a false theorem. 006 inequality likewise explicitly assumes no further information; clarification concerns the architecture rather than the conditional mathematics.
- All 34 reference matches are Claude's bibliographic audit (not verification of every attributed claim). REG independently checked additional records for Chow (IBM/IEEE), Birgisson (NDSS), Cover & Thomas (Wiley DOI and second-edition page: 2005 first/2006 copyright and edition dates), Parfit (OUP 1986 record), W3C PROV-DM (2013 recommendation), Hardy (bibliographic record), Zep (arXiv 2501.13956), Louck (arXiv 2606.24322 mirror), Salas (arXiv 2608.12761 mirror), and Xu (Pith and other secondary records report 12 August 2026 for 2608.12476; primary listing inaccessible; no priority accusation). Remaining references not individually rechecked by REG; full-text attribution verification remains open.
- Structured, synthetic test results demonstrate matched semantics, not superiority under noisy language extraction or real histories. Negative results retained. No live benchmark key accessed, no FCC-WIT-001B run, no claims of consciousness/identity equivalence.

Disposition: review-only draft. Do not merge or promote based on this receipt.
