# Hypothesis triage

Status: DRAFT, proposed by Claude under Directive 007, awaiting Noah.Physical. Nothing has been removed from any paper.

All 56 numbered hypotheses in the FCC prospectus and Papers 002-006 were reviewed. 9 to pursue, 19 merge into those, 14 are engineering tests, 8 are settled or true by design, 6 are deferred.

## The six questions worth testing
| Priority | Question | Why it is still open | First step | Stop if |
|---|---|---|---|---|
| P1 | When AI witnesses share hidden sources, does provenance data improve confidence beyond plain calibration? | Louck names correlated corroborators as a limit; FCC-WIT-001B is already preregistered | Independent check of 001B v0.3, then the approved synthetic run | 001B failure criteria are met |
| P2 | When a model must turn messy language into records, do typed corrections and attribution survive better than in strong baselines? | OF-EXP-003 moved the question from storage to extraction | Sealed memory test with full context, RAG, SQL and governed arms | Governed does not beat SQL with the same extractor by the preset margin |
| P3 | At equal total storage, does structure-preserving compression keep more than generic compression? | No evidence either way | Synthetic histories with archives and indexes counted in the budget | No gain beyond the preset margin |
| P4 | After a model change, are corrections, revocations and rollback restored correctly, and at what cost? | The survey found no work reporting recovery success or cost | Multi-step restore test with injected failures | Ordinary database restore does as well |
| P5 | Do long personal records predict later judgments and what will matter to a person? | Cannot be answered with synthetic data | Ethics review and consent first | A simple initial-rating or static-profile baseline does as well |
| P6 | Does separating evidence, inference and fiction help people spot unsupported claims? | Human question | Ethics review first | No improvement in detection |

Every test needs an evidence-removed control, so that recovery can be told apart from guessing. P1 and P2 come first: both can start at $0 with existing subscriptions, within the approval gates.

## Every hypothesis
| ID | Short form | Proposed disposition | Reason or destination |
|---|---|---|---|
| FCC H01 | Diverse evidence improves recovery | MERGE | P1 |
| FCC H02 | Causal order beats raw timestamps | RETIRE AS HYPOTHESIS | Established distributed-systems result |
| FCC H03 | Distinct histories can look identical | RETIRE AS HYPOTHESIS | Mathematical fact |
| FCC H04 | Continuity-aware compression wins at equal storage | PURSUE | P3 |
| FCC H05 | Long influence predicts significance | PURSUE | P5, needs ethics review |
| FCC H06 | Source recovery limits summary erosion | TEST AS ENGINEERING | Expected; measure the size |
| FCC H07 | Long records predict decisions | PURSUE | P5, needs ethics review |
| FCC H08 | Experience makes agents diverge | DEFER | Not needed for continuity claims |
| FCC H09 | Endpoint cannot prove process continuity | RETIRE AS HYPOTHESIS | Mathematical fact |
| FCC H10 | Separating memory from authority reduces bad actions | TEST AS ENGINEERING | Shown in 2026 prior work |
| FCC H11 | Dependence modeling improves calibration | PURSUE | P1; only against strong baselines |
| FCC H12 | Typed ignorance improves recovery | MERGE | P2 |
| FCC H13 | Authoritative world state improves consistency | TEST AS ENGINEERING | Expected against narrative-only memory |
| FCC H14 | Immersion improves understanding safely | DEFER | Human study; later |
| FCC H15 | External infrastructure improves migration | MERGE | P4 |
| 002 H1 | Claim-state beats temporal retrieval | MERGE | P2; store-level version not supported |
| 002 H2 | Attribution edges cut speaker errors | MERGE | P2 |
| 002 H3 | External checks cut unauthorized promotion | TEST AS ENGINEERING | Shown in 2026 prior work |
| 002 H4 | Checkpoints beat narrative summaries | MERGE | P4 |
| 002 H5 | Benefit shrinks against equal baseline | RETIRE AS HYPOTHESIS | Consistent with OF-EXP-003 at store level; keep as the expected null |
| 003 H1 | External mediation beats model-only | TEST AS ENGINEERING | Shown in prior work |
| 003 H2 | Revocation checks cut stale approvals | RETIRE AS HYPOTHESIS | True by construction |
| 003 H3 | Action binding and replay protection work | TEST AS ENGINEERING | Standard security test |
| 003 H4 | Continuity-aware restore cuts authority errors | MERGE | P4 |
| 003 H5 | Any SOV1 benefit lies in recovery and audit | PURSUE | P4; the useful form of the SOV1 claim |
| 003 H6 | Governance adds friction | TEST AS ENGINEERING | Measure with every test |
| 004 H1 | Portable state beats rolling summaries | MERGE | P4 |
| 004 H2 | Temporal and provenance links cut errors | MERGE | P2 |
| 004 H3 | External policy restore cuts unauthorized acts | TEST AS ENGINEERING | Same test as 003 H1 |
| 004 H4 | Repeated lossy steps raise error | TEST AS ENGINEERING | Expected; measure the size |
| 004 H5 | Long records predict decisions | MERGE | P5 |
| 004 H6 | Migration keeps declared invariants | PURSUE | P4; add multi-step tests |
| 004 H7 | Endpoint observers cannot tell histories apart | RETIRE AS HYPOTHESIS | Mathematical fact |
| 004 H8 | Functional metrics predict circuits better | DEFER | Needs neuroscientists |
| 005 H1 | Anchor compression cuts distortion | PURSUE | P3 |
| 005 H2 | Correction edges cut stale answers | MERGE | P2 |
| 005 H3 | Reference patterns predict significance | MERGE | P5 |
| 005 H4 | Separate reported and inferred emotion | PURSUE | P5; can start with synthetic text |
| 005 H5 | Long evidence predicts decisions | MERGE | P5 |
| 005 H6 | Typed perspectives cut misattribution | MERGE | P2 |
| 005 H7 | Source recovery limits loss | TEST AS ENGINEERING | Same test as FCC H06 |
| 005 H8 | Purpose-bound inheritance cuts disclosure | TEST AS ENGINEERING | Access-control test plus a consent study |
| 005 H9 | Anchors survive model replacement | MERGE | P4 |
| 005 H10 | Conventional retrieval may match it | RETIRE AS HYPOTHESIS | Supported at store level; keep as the expected null |
| 006 H1 | Structure-preserving compression wins | MERGE | P3 |
| 006 H2 | Typed corrections cut stale answers | MERGE | P2 |
| 006 H3 | Dependence-aware beats misspecified independence | RETIRE AS HYPOTHESIS | Known; opponent is wrong by design |
| 006 H4 | External authorization cuts unauthorized acts | TEST AS ENGINEERING | Same test as 003 H1 |
| 006 H5 | Portable state keeps invariants | MERGE | P4 |
| 006 H6 | CWP cuts re-explaining | DEFER | Human study; after P2 |
| 006 H7 | World state cuts contradictions | TEST AS ENGINEERING | Same test as FCC H13 |
| 006 H8 | Spatial navigation speeds recovery | DEFER | Human study; later |
| 006 H9 | Anchors improve judgment prediction | MERGE | P5 |
| 006 H10 | Separating evidence, inference and fiction helps users | PURSUE | P6; human study with ethics review |
| 006 H11 | Receipts cut duplicates and false completion | TEST AS ENGINEERING | Idempotency is standard; measure false completion |
| 006 H12 | Integrated system adds value | DEFER | Only after P1 to P4 show component value |
