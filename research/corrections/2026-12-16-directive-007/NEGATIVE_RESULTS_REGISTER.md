# Negative results and unsupported claims register

Status: DRAFT, not approved, not canon. Date: 2026-12-16. Author and authority: Noah Alexander Hawkes. Drafted by: Claude (Anthropic) under Directive 007. The published v1.0 manuscript is unchanged.

Negative entries are kept with the same priority as positive ones. Do not delete an entry; add a dated follow-up.

| ID | Result | Evidence | Status |
|---|---|---|---|
| N-01 | Governed registry shows no advantage over bitemporal SQL or event sourcing in storage and query semantics | OF-EXP-003: 15,000/15,000 agree | Verified here, synthetic, self-authored |
| N-02 | All ten OF-MEM-002 invariants have a working form in plain SQLite | OF-EXP-003 part B: 10/10 with mutation tests | Verified here; invariant 9 extended to retrieval and projection in v2 |
| N-03 | OF-EXP-002 cannot distinguish its methods | exp002_identity.js | Verified here |
| N-04 | Empirical calibration ties exact inference in 001A | Archived run, REG replication, this audit | Verified three ways |
| N-05 | 001A reversal disappears under copying with equal marginal and correlation | exact001.py | Verified here, exact |
| N-06 | 001A cost gain shrinks from 18.7% to 0.7% under copying | exact001.py | Verified here, exact |
| N-07 | Platt and isotonic recalibration do not repair the 001A independence model | recal001.py | Verified here |
| N-08 | Ordinary policy engine matches the Paper 003 gate on 6/6 fixtures | math_checks.py | Verified here |
| N-09 | Paper 006 information bound fails for a renderer with prior knowledge | math_checks.py | Verified here, counterexample |
| N-10 | Paper 004 one-step condition alone does not give trajectory equality | math_checks.py | Verified here, counterexample |
| N-11 | Adaptive policy lost to always-retrieve, 1.453 against 1.363 | RR-CCS-003 | Reported in repository; not rerun here |
| N-12 | Strong Continuity Preservation Bound not established | RR-CCS-003 | Reported in repository |
| N-13 | Core idea of Paper 002 has close, earlier prior work with experiments | arXiv:2608.12476 | Verified by reading the source |
| N-14 | IB-EXP-001 answer key exposed to an AI session | This session | Verified; benchmark quarantined |
| N-15 | RSI-001: feedback-guided search shows no advantage over equal-budget random search at the stated penalty | Review on 40 fresh seed pairs: +1.30 utility, 95% interval -2.22 to +4.93 | Verified here |
| N-16 | RSI-001: an equally tuned off-the-shelf matcher beats both search arms | 587.0 against 545.7 and 544.4 utility | Verified here; scorers chosen by a reviewer who had seen the noise types |
| N-17 | RSI-001 "corrected facts" measures name matching, not correction handling | 0 disagreements in 1,894 accepted answers | Verified here |

## Comparative claims without support
| Claim | Where | Finding |
|---|---|---|
| Governed memory improves correction survival over matched temporal retrieval | 002 H1, 006 H2 | No support; N-01 points the other way for equivalent stores |
| Anchor or structure-preserving compression beats generic compression | 005 H1, 006 H1 | Untested |
| Portable state beats narrative checkpoints | 002 H4, 003 H4, 004 H1 | Untested with real models. A rolling summary lost badly in OF-EXP-002R, but that summary was deliberately simple |
| Integrated architecture adds value over strong components | 006 H12 | Untested |
| Perfect scores for governed memory | OF-EXP-002 results | Artifact of identical code |

The papers present the H-numbered items as hypotheses, not results. The only actual overstatement found in a results file is OF-EXP-002.
