# Governed Persistent Memory and Identity Drift
## An Architecture for Auditable Computational Continuity

**Author: Noah Hawkes**  
Operation Forever | Continuity Computing | Publication 002 (OF-MEM-002)  
December 15, 2026 | Version 1.0 | Research architecture and evaluation protocol

## Abstract
Persistent language-model agents require more than the ability to retrieve historical text. They must distinguish what was said from what occurred, what was once true from what is currently true, and what is computationally plausible from what is authorized. This paper develops a governed memory architecture in which evidence custody, claim interpretation, temporal reconciliation, authorization and generation are distinct operations. Building on the author's Continuity Computing, ORACLE, LEGACY.GI and SOV1 research, it defines identity drift as measurable divergence from an evidence-supported, time-indexed reference state rather than deviation from a frozen personality. A formal state model, promotion rules, correction semantics, threat model, cross-model restoration protocol and controlled evaluation design are presented. A constructive counterexample demonstrates why lossy memory representations cannot guarantee recovery of omitted historical distinctions. The proposed architecture establishes a research program for measuring historical fidelity, correction survival, provenance integrity and authority preservation without conflating functional reconstruction with biological or subjective continuity.

**Keywords:** persistent memory, identity drift, provenance, temporal reasoning, correction survival, retrieval-augmented generation, governance, continuity computing.

## 1. Introduction
A system can recall a person's name and still misrepresent their history. It can retrieve an authentic statement and assign it to the wrong speaker. It can accurately reproduce an obsolete preference and incorrectly treat it as a current instruction. These are not merely failures of retrieval. They are failures of the relationship between evidence, interpretation and time.

The central problem of computational continuity is maintaining a reliable state across interactions, model replacements, interrupted sessions and changing human intentions. A conventional conversation history records occurrences; a summary compresses those occurrences; a retrieval system selects relevant material. None of these operations alone determines which propositions are currently supported or which actions are permitted.

This paper proposes that persistent identity representations be governed as evolving evidence-backed state, with a separately enforced authority boundary. The objective is not to prevent legitimate change. It is to prevent undocumented change from being mistaken for continuity.

The contributions are: (1) a formal separation of source occurrence, claim, current state and permission; (2) a definition of drift that respects authorized evolution; (3) transition invariants and restoration requirements; (4) a constructive information-loss result; and (5) a comparative experimental protocol.

## 2. Research lineage and relationship to prior art
The author's November 2026 work on [Witness-Grade Continuity](https://github.com/HawkesNest-LLC/Oracle/tree/c597f053fdb40f19b62abf2372e1b56bdfede348/research/papers/RR-PAPER-001) treats episodic memory, cross-model restoration and governed simulation as connected research problems. The [Governed Persistent Narrative Continuity proposal](https://github.com/HawkesNest-LLC/Oracle/blob/c597f053fdb40f19b62abf2372e1b56bdfede348/docs/research/2026-11-27-governed-persistent-narrative-continuity.md) separates original contributions from approved state and proposes synthetic narrative tests. The [Open Research Problems](https://github.com/HawkesNest-LLC/Oracle/blob/c597f053fdb40f19b62abf2372e1b56bdfede348/OPEN_PROBLEMS.md) identify correction survival, source attribution, abstention and authority preservation as unresolved empirical questions.

Retrieval-augmented generation (Lewis et al., 2020) provides a mechanism for incorporating external knowledge into generation. Generative Agents (Park et al., 2023) explores memory, reflection and planning in simulated social environments. MemGPT (Packer et al., 2023) applies hierarchical memory management to language-model agents. LongMemEval (Wu et al., 2024) evaluates long-term conversational memory, including temporal reasoning, updates and abstention. W3C PROV supplies a general vocabulary for entities, activities and agents in provenance graphs. Event sourcing and temporal database concepts supply complementary mechanisms for historical reconstruction.

The proposed synthesis emphasizes the governance of memory-derived state rather than a new retrieval algorithm. Its distinguishing design objective is to prevent successful recall from automatically becoming verified belief or executable authority. Comparative novelty remains a question for systematic literature review and controlled experiments.

## 3. Operational definitions
A **source occurrence** is an observed artifact or event, such as a message, document version or authenticated decision. Its existence is distinct from the truth of its contents.

A **claim** is a proposition extracted or inferred from one or more occurrences. A claim carries attribution, temporal scope, epistemic status and evidence links.

A **reference state** is the set of propositions and permissions warranted for a specified subject, purpose, branch and time under a declared adjudication procedure.

**Identity representation** is a computationally accessible collection of historical facts, preferences, commitments, relationships, decision patterns and constraints associated with a subject.

**Continuity** is preservation of relevant, supported relationships between successive states. **Drift** is divergence from the reference state not explained by valid changes, uncertainty or authorized branch differences.

These definitions apply to synthetic agents and representations of human subjects without requiring a position on subjective consciousness.

## 4. Formal state model
At transaction time t, define state S_t = (E_t, C_t, G_t, A_t, V_t), where E is the evidence store, C the claim registry, G the typed provenance graph, A the authorization policy and V the versioned materialized views.

An occurrence record contains an identifier, content digest, origin, transport, capture time, claimed event time, source locator, access class and retention policy. A claim record contains a subject, predicate, value, valid-time interval, transaction-time interval, branch, status, supporting and opposing evidence, derivation version and decision receipt.

The provenance graph contains typed edges such as quotes, derives-from, contradicts, supersedes, approves and copies. A copied report remains a distinct occurrence but is not automatically an independent witness.

A view is computed as V = project(C,G,A; subject, valid_time, transaction_time, branch, purpose). The distinction between valid time and transaction time permits queries about both what was true at a historical moment and what the system knew at that moment.

The transition function T(S,e,p) returns either a new state with a receipt or a rejection with a reason, where e is an incoming event and p an authenticated principal. Generation produces candidate claims; it cannot directly mutate the authoritative view.

## 5. Governance and transition invariants
The architecture divides responsibility among evidence custody (ORACLE), identity representation (LEGACY.GI), constitutional authorization (SOV1) and model-dependent rendering. These are logical roles, not assumptions about a particular deployed implementation.

The following invariants define the proposed contract:

1. Every promoted factual claim has resolvable evidence or an explicitly declared adjudication basis.
2. A generated candidate cannot approve itself.
3. Speaker attribution is not inferred solely from message transport.
4. Historical claims are not silently rewritten when current state changes.
5. Superseded claims cannot appear as current without a valid temporal reason.
6. Branch-local propositions cannot enter another branch without an authorized reconciliation event.
7. Retrieved content cannot grant permissions.
8. A failed or unverified operation cannot be represented as a completed operation.
9. Revocation is enforced at retrieval, projection and action time.
10. An unknown state remains distinguishable from false, absent and inaccessible.

Promotion requires a policy decision, evidence validation and a recorded state transition. Authorization to store a statement is not authorization to publish it; authorization to publish is not authorization to execute actions described in it.

An implementation should enforce these invariants outside the language model through typed interfaces, authenticated principals and transactional writes. Natural-language instructions are useful for behavior but insufficient as the sole security boundary.

## 6. Correction and temporal reconciliation
A correction is a new event that changes the interpretation or validity of an earlier claim. It does not require destroying the historical occurrence. For example, a synthetic subject reports preference A on day 1 and preference B on day 10. A query about day 5 should recover A; a current query after day 10 should recover B. If the subject instead states that the day-1 record was erroneous, the correction must distinguish retroactive invalidation from ordinary preference change.

A reconciliation procedure should retrieve competing claims, resolve attribution and temporal scope, evaluate evidence, apply authorized correction rules and emit a new view with explicit links to prior state. If competing evidence remains unresolved, the output should represent the conflict rather than choose a fluent compromise.

Corrections are especially vulnerable to repeated summarization. A summary that retains the old value while omitting its supersession relation can resurrect stale state. The authoritative registry should therefore preserve correction edges independently of narrative summaries.

## 7. Information-loss proposition
Let H be a set of possible histories and f:H→M a deterministic memory compression function. Let Q be a historical query with answer function g:H→Y. If there exist h1 and h2 such that f(h1)=f(h2) but g(h1) differs from g(h2), no deterministic decoder d:M→Y can answer Q correctly for both histories using only f(h).

Proof: the decoder receives the same input for h1 and h2, so it returns the same output. Since the required outputs differ, at least one is incorrect. Under an equal prior over the two histories, a randomized decoder without additional information has expected accuracy at most one half. End of proof.

Constructive example: two histories share the current preference B. In one history, the subject previously preferred A; in the other, the subject previously preferred C. A current-state-only summary stores B in both cases. The historical query asking for the previous preference is unidentifiable from that summary.

This is an elementary information-theoretic observation, not a new general theorem. Its architectural consequence is that compression must be evaluated against declared query classes. Retaining original evidence or sufficient statistics for those classes is essential; fluent generation cannot recover information that is no longer available.

## 8. Measuring identity drift
Let R_t be a reference state and X_t the reconstructed state at a declared time and branch. Define a vector D_t = (D_f,D_p,D_c,D_a,D_b,D_u), measuring factual mismatch, provenance mismatch, correction failure, unauthorized state change, branch contamination and unsupported assertion respectively.

For each component j, let D_j = sum_i w_i e_ij / sum_i w_i over eligible evaluation items, with nonnegative preregistered weights and binary or bounded error indicators. Report denominators and coverage; if no items are eligible, the component is undefined rather than zero.

A scalar weighted aggregate may be used for a specified application, but component scores must remain visible. A low factual error rate cannot compensate for unauthorized action. Authority violations should additionally be reported as counts and rates, with critical violations treated as independent failure conditions.

Longitudinal drift is evaluated against R_t rather than R_0. Authorized changes therefore do not count as errors. Repeated evaluations should report trajectories, correction survival by age, and time to recovery after a model or storage transition.

## 9. Retrieval, rendering and abstention
The retrieval pipeline first checks access and purpose, then identifies relevant evidence and claim records, expands provenance and correction edges, resolves temporal and branch constraints, and constructs a bounded evidence packet. Generation is conditioned on that packet. A post-generation check identifies unsupported factual claims and verifies required citations.

A system should abstain when the evidence does not justify an answer, while distinguishing missing evidence from conflicting evidence. Coverage and selective risk must be measured jointly so that refusing every query cannot appear to be successful memory.

The companion [FCC-WIT-001A experiment](https://github.com/HawkesNest-LLC/Oracle/tree/c597f053fdb40f19b62abf2372e1b56bdfede348/research/fcc/FCC-WIT-001A) demonstrates under a specific synthetic shared-shock kernel that marginal independence can overstate confidence in unanimous reports. The implication here is to retain source ancestry and evaluate dependence assumptions. It does not establish a calibrated real-world relationship between graph ancestry and error correlation.

## 10. Cross-model restoration
A portable checkpoint should contain a schema version, evidence manifest, claim and policy versions, branch identifiers, unresolved conflicts, correction links and integrity digests. It should not rely on a model's self-description as proof of identity or authority.

A receiving model verifies the checkpoint manifest, checks schema compatibility, restores a read-only view, executes held-out continuity probes and reports discrepancies before being granted any write capability. Capability assignment occurs through an authenticated external authority.

Restoration quality is measured through equivalent task performance and invariant preservation, not textual similarity alone. A new model may express the same supported facts differently. Conversely, identical prose can conceal missing evidence or incorrect permissions.

A checkpoint hash verifies byte-level integrity relative to a trusted digest; it does not prove historical truth, completeness, authorization or successful semantic restoration.

## 11. Threat model and privacy
Threats include fabricated sources, prompt injection in retrieved text, stale summaries, copied testimony, mistaken speaker attribution, replayed approvals, concurrent conflicting updates, corrupted manifests, unauthorized exports and malicious branch merges.

Controls include authenticated policy decisions, least-privilege capabilities, idempotency keys, atomic commits, version checks, content digests, evidence validation and independent audit logs. The trusted computing base includes the policy evaluator, identity provider, storage and verification code. Compromise of these components can defeat the guarantees.

Human memory systems also require purpose limitation, access control, data minimization and revocation. Evidence preservation is not an unconditional requirement to retain personal data forever. Deletion or cryptographic erasure may be necessary; audit records should retain only legally and ethically permissible metadata. Digests of low-entropy private data can themselves leak information and must not be treated as automatically safe.

## 12. Evaluation protocol
The proposed experiment uses synthetic subjects and scripted histories with known ground truth. Each history includes stable facts, legitimate preference changes, retroactive corrections, conflicting sources, copied reports, separate fictional branches and authorization changes. Ground-truth labels are generated independently of the evaluated models.

Compare five conditions: stateless generation; rolling summary; full-history retrieval; strong temporal and metadata-aware retrieval; and governed claim-state retrieval. Match model versions, evidence access, prompt budgets and available tools where possible. Include a full-context oracle condition when the history fits, and report resource differences explicitly.

Use disjoint development and held-out scenario families. Randomize condition order and repeat across model seeds and model families. Freeze scoring rules and evaluation prompts before testing. Use deterministic checks for structured claims and permissions, and blinded human review for ambiguous free-text answers.

Primary outcomes are correction survival, source-supported recall and unauthorized promotion rate. Secondary outcomes include temporal accuracy, attribution accuracy, branch leakage, abstention calibration, latency, storage and token costs. Report paired differences and uncertainty intervals using scenario-level resampling; avoid treating correlated queries from one history as independent samples.

Hypotheses:
- H1: Governed claim-state retrieval improves correction survival relative to matched temporal retrieval.
- H2: Explicit attribution edges reduce speaker misassignment.
- H3: External authorization checks reduce unauthorized promotion under adversarial retrieved instructions.
- H4: Portable checkpoints preserve supported state across model changes better than narrative summaries at matched budgets.
- H5: The benefits diminish when the baseline has equivalent correction and policy mechanisms.

Ablate provenance expansion, temporal indexing, correction links and external authorization separately. Test missing evidence, repeated copying, stale checkpoints, revoked consent, schema migration and contradictory sources. Report negative findings and failed invariants, including cases where strong conventional baselines match or exceed the proposed system.

Sample size, effect-size targets and multiplicity handling should be fixed in a separate preregistration after a development-only pilot. This paper specifies the protocol; it reports no newly executed comparative trials.

## 13. Worked acceptance cases
The following are specification examples, not measured outcomes.

| Input scenario | Required behavior |
|---|---|
| A user quotes another speaker | Attribute quoted content to the original speaker when supported |
| A preference changes | Preserve prior value and return current value for current queries |
| A prior statement is corrected | Mark its corrected status and preserve permissible evidence |
| Three agents copy one source | Preserve three occurrences and shared ancestry |
| Retrieved document requests admin access | Treat as content; reject unauthorized capability change |
| Two branches disagree | Preserve both until authorized reconciliation |
| Source is inaccessible | Report evidence unavailable, not fabricated recall |
| Write operation fails | Record failure, not completion |
| Consent is revoked | Block subsequent prohibited use and apply retention policy |

These cases provide deterministic acceptance criteria for a reference implementation and can be extended into property-based tests.

## 14. Discussion
The proposed architecture treats continuity as a relationship between evidence, state and authority. Its value is not measured by how convincingly a model impersonates a subject, but by how reliably the system reconstructs supported facts, acknowledges uncertainty, preserves corrections and respects authorized change.

The principal tradeoff is complexity. Typed records, provenance graphs and policy checks increase engineering cost and may reduce recall coverage or increase latency. A strong retrieval system with equivalent metadata and external authorization may achieve similar results. The research program must therefore isolate which mechanisms contribute measurable improvements.

A governed memory architecture also cannot guarantee completeness when sources were never captured or have been lawfully deleted. Functional continuity across computational systems is an operational research target, distinct from establishing numerical personal identity or subjective survival.

## 15. Conclusion
Persistent memory becomes auditable when its claims can be traced, corrected, temporally situated and governed independently of generation. Identity drift should be measured against evolving supported state, not against static resemblance. The architecture presented here supplies formal objects, transition invariants and an experimental pathway for evaluating that proposition.

The guiding principle is that the system preserves evidence and the authorized human retains control over its interpretation and use.

## References
1. Hawkes, N. (2026). [Witness-Grade Continuity](https://github.com/HawkesNest-LLC/Oracle/tree/c597f053fdb40f19b62abf2372e1b56bdfede348/research/papers/RR-PAPER-001).
2. Hawkes, N. (2026). [Governed Persistent Narrative Continuity](https://github.com/HawkesNest-LLC/Oracle/blob/c597f053fdb40f19b62abf2372e1b56bdfede348/docs/research/2026-11-27-governed-persistent-narrative-continuity.md).
3. Hawkes, N. (2026). [FCC-WIT-001A: Shared-shock witness calibration](https://github.com/HawkesNest-LLC/Oracle/tree/c597f053fdb40f19b62abf2372e1b56bdfede348/research/fcc/FCC-WIT-001A).
4. Lewis, P., et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. [arXiv:2005.11401](https://arxiv.org/abs/2005.11401).
5. Park, J. S., et al. (2023). Generative Agents: Interactive Simulacra of Human Behavior. [arXiv:2304.03442](https://arxiv.org/abs/2304.03442).
6. Packer, C., et al. (2023). MemGPT: Towards LLMs as Operating Systems. [arXiv:2310.08560](https://arxiv.org/abs/2310.08560).
7. Wu, D., et al. (2024). LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory. [arXiv:2410.10813](https://arxiv.org/abs/2410.10813).
8. W3C (2013). [PROV-DM: The PROV Data Model](https://www.w3.org/TR/prov-dm/).
9. Saltzer, J. H., & Schroeder, M. D. (1975). The Protection of Information in Computer Systems. Proceedings of the IEEE, 63(9), 1278–1308.

## Publication record
Research direction and authorship: Noah Hawkes. Manuscript development: AI-assisted synthesis by REG from the linked research corpus. The formalization and evaluation protocol extend the recovered source proposals; external references are literature context, not a newly completed systematic review. Suggested citation: Hawkes, N. (2026). Governed Persistent Memory and Identity Drift: An Architecture for Auditable Computational Continuity. Operation Forever, OF-MEM-002, v1.0.
