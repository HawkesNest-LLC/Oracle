# LEGACY.GI: The Architecture of Autobiographical Identity Preservation
**Author: Noah Hawkes**  
Legacy General Intelligence | Operation Forever | Publication 005 (OF-LGI-005)  
15 December 2026 | Version 1.0

## Abstract
Autobiographical identity is organized not only around remembered events but also around their interpretation, emotional significance, relationships and subsequent influence on judgment. Digital archives preserve artifacts but do not necessarily preserve these relations. LEGACY.GI (Legacy General Intelligence) proposes a governed architecture for reconstructing the documented trajectory of a human life. This paper recovers five components from the author's April 2025 white paper: the Memory Anchor Layer, Emotional Execution Loop, Recursive Identity Stack, Temporal Signal Map and Sovereign Continuity Protocol. It reformulates these components using evidence-linked state, rate-distortion theory, longitudinal significance estimation and purpose-bound authorization. Cognitive neuroscience informs the distinction between episodic recollection, autobiographical knowledge and reconstructive memory. A comparative evaluation protocol tests whether selective structure-preserving compression improves continuity-relevant recall under equal resource budgets. Generational transmission is treated as consent-governed documentary inheritance rather than automatic transfer of personhood. The framework supplies operational definitions, conditional mathematical results and falsifiable hypotheses for preserving the meaning and history of a life without manufacturing missing experience.

## 1. Introduction
A photograph records a moment. A letter records an expression. Neither necessarily records why the moment mattered, how the expression was understood or whether the person's interpretation changed over subsequent decades. An archive of a life therefore presents a problem of relational reconstruction, not simply storage.

The original LEGACY.GI thesis identified the boundary between imitation and preservation as its motivating problem. A system trained to generate plausible language about a person may be convincing without possessing evidence of that person's actual history. A preservation system instead seeks to retain the documented origins, context and corrections of the representation.

This paper develops that aspiration into a measurable engineering program. Its unit of preservation is not an isolated sentence or an assumed digital self, but an evidence-supported relationship among events, people, interpretations, decisions and time.

## 2. Historical architecture and provenance
The recovered LEGACY_GI_WhitePaper_v1_HawkesNest.pdf contains a thesis attributed to Noah Hawkes and dated April 2025, alongside AI review and repeated versions of the thesis. The date is an internal document attribution, not an independently established invention-priority date. The five original components are explicitly described in that source. The present edition preserves their names while replacing broad guarantees with operational requirements.

| Historical component | Operational interpretation |
|---|---|
| Memory Anchor Layer (MAL) | Evidence-linked event and significance records |
| Emotional Execution Loop (EEL) | Context-sensitive representation of reported affect and its evolution |
| Recursive Identity Stack (RIS) | Versioned identity-state transitions and correction history |
| Temporal Signal Map (TSM) | Time-indexed retrieval, recurrence and longitudinal influence |
| Sovereign Continuity Protocol (SCP) | Consent, access, delegation, inheritance and revocation policy |

The original Light Compression Law motivates preservation of meaningful context under compression. Its historical sovereignty and recursion-key concepts motivate authenticated authorization and controlled derivation. Neither terminology nor possession of a key establishes legal ownership of a person.

The source is privately held and is not reproduced or linked to a private access locator here. Its historical description is independently locatable in the public [RR-PAPER-001 evidence ledger](https://github.com/HawkesNest-LLC/Oracle/blob/9d6910ed0ef881755442f376f920b5295d64ea27/research/papers/RR-PAPER-001/CLAIMS_AND_EVIDENCE.md). The later [SOV1 Cognitive Mirror](https://github.com/HawkesNest-LLC/Oracle/blob/9d6910ed0ef881755442f376f920b5295d64ea27/docs/rendered-reality/research/2026-11-15_SOV1_COGNITIVE_MIRROR_RESEARCH_PREPRINT_V01.md) situates LEGACY.GI within provenance-grounded cognitive partnership. This publication continues that lineage rather than replacing its historical documents.

## 3. Cognitive neuroscience foundations
Tulving distinguished episodic memory, involving recollection of experienced events, from semantic knowledge. Conway and Pleydell-Pearce's self-memory system describes autobiographical remembering as construction involving autobiographical knowledge and current goals. This suggests that a useful digital representation should distinguish specific episodes, generalized knowledge and later interpretation.

Human memory is reconstructive. Schacter's work on memory errors identifies mechanisms through which recollection can become distorted. The hippocampus and distributed cortical systems contribute to episodic memory, while emotional arousal can modulate consolidation through mechanisms involving the amygdala, as reviewed by McGaugh. Emotional vividness is not a guarantee of accuracy: Talarico and Rubin's flashbulb-memory study distinguishes confidence from consistency.

These findings motivate separate records for contemporaneous evidence, retrospective recollection and reported confidence. They do not establish that a computational archive reproduces the biological mechanisms of remembering. LEGACY.GI is an external representational architecture informed by memory science, not a neural model.

## 4. Autobiographical state
Let H_t denote the latent lived history up to time t, E_t the available evidence, and X_t the governed computational representation. H_t is not assumed fully observable. Define

    X_t = (E_t, C_t, R_t, J_t, S_t, U_t, A_t),

where C contains claims and corrections, R relationships, J documented judgments and commitments, S significance assessments, U unresolved uncertainty, and A authorization state.

A source occurrence records origin, transport, capture time, event time, content digest, access policy and source locator. A derived claim records its evidence, interpretation version, temporal scope and epistemic status. A reported emotion is a claim about a person's report or an observation, not direct access to subjective experience.

The representation is evaluated against an independently adjudicated reference for supported questions. Missing evidence remains missing; the system must not fill autobiographical gaps with statistically plausible events.

## 5. Memory Anchor Layer
A memory anchor is a structured reference to an event or enduring theme. Define anchor a_i as

    a_i = (id, event_interval, sources, participants, claims,
           affect_reports, significance_reports, links, permissions).

Links may encode causal hypotheses, documented influence, contradiction, recurrence, correction or relationship change. The edge type and evidence basis must be explicit. An inferred causal link cannot be promoted to a documented causal fact merely because it is narratively compelling.

Anchors need not be emotionally intense. Routine experiences, repeated commitments and ordinary relationships may carry substantial longitudinal importance. The architecture therefore preserves multiple significance dimensions rather than ranking all memories by emotional arousal.

A synthetic example: a person records an unsuccessful project, later identifies a lesson learned, and years afterward cites that lesson when making a different decision. The anchor connects three dated occurrences. It preserves the original failure, later interpretation and documented influence without claiming that the first event uniquely caused the later decision.

## 6. Emotional Execution Loop
The historical EEL is operationalized as an updating model of reported emotional context. Let z_i(t) be a vector of dated assessments for anchor i, including valence, arousal, personal relevance and confidence where available. Each entry carries its source and whether it was self-reported, observed or inferred.

A new assessment appends a record rather than replacing the earlier report. A person may remember an event differently over time; the changing interpretation is itself part of the historical record.

For a task q, a retrieval score may combine relevance, temporal fit and significance:

    score(i,q,t) = alpha rel(i,q) + beta sig(i,t) + gamma temporal(i,q,t),

with normalized components and nonnegative weights fixed for the task. Authorization and evidence requirements are hard filters, not additive terms that can be outweighed by high emotional relevance.

The EEL does not require the system to experience emotion. Its testable purpose is to preserve and appropriately retrieve documented emotional context while avoiding unsupported attribution.

## 7. Temporal Signal Map and longitudinal significance
Initial intensity and enduring importance are different quantities. Let s_i(t) be a subject's dated significance rating for event i, and let r_i(t) count documented later references under a declared observation window. A candidate predictive model is

    predicted_s_i(t+h) = f(s_i(t), r_i(t), context_i, elapsed_time).

Compare this model against initial-rating-only, recency-only and frequency-only predictors using held-out future ratings. Repeated references are not independent confirmations of historical truth, and frequency may reflect recording habits rather than importance.

Missing ratings must not be encoded as zero significance. Sampling and availability biases should be reported. A longitudinal study must distinguish prediction of future self-reported importance from prediction of objectively causal influence.

The Temporal Signal Map indexes both event time and recording time, allowing a query to reconstruct what was known at a historical date as well as what is currently believed about that date.

## 8. Recursive Identity Stack
Define an update operation

    X_(t+1) = T(X_t, e_t, p_t),

where e_t is an incoming evidence or correction event and p_t is its authenticated authorization context. Generated interpretations enter as candidates. Promotion requires evidence and policy checks. Rejected interpretations remain distinguishable from adopted judgments.

Recursion means repeated state reconstruction and revision, not an assumption of uninterrupted consciousness. A valid transition preserves prior source occurrences subject to lawful retention rules, records supersession and maintains branch identity.

If X_0→X_1→...→X_n is a Markov chain of successive compressions with no additional evidence, the data-processing inequality implies I(H;X_n) <= I(H;X_0). This does not specify a universal rate of degradation. Recovery of original evidence may restore information unavailable in a compressed intermediate state.

The design implication is to preserve source access and correction relations rather than relying indefinitely on summaries of summaries.

## 9. Light Compression Law as an optimization problem
Let C(E) be a compressed representation and B its total storage budget, including any retained archive, index and metadata required for decoding. Let Q be a declared distribution of continuity-relevant queries. Define distortion

    D(C) = E_[q~Q] [sum_j w_j loss_j(answer(C,q), reference(q))],

with nonnegative weights summing to one. Candidate loss dimensions are decision, correction, temporal, relational, provenance and uncertainty fidelity. These six dimensions are measurement instruments, not an exhaustive definition of LEGACY.GI.

The optimization is to minimize D(C) subject to storage cost <= B and hard privacy and authorization constraints. The hypothesis is that structure-preserving compression may outperform generic compression at matched budgets. It is not guaranteed by the definition.

If two distinct histories map to the same compressed state but require different answers to a query, no decoder using only that state can guarantee correctness for both. This elementary collision argument establishes why a compression policy must declare its target query classes and preserve uncertainty about omitted distinctions.

## 10. Relationship and judgment preservation
Relationships should be represented as dated, evidence-supported relations with separate perspectives. One person's description of a relationship does not establish another person's private beliefs. Conflicting accounts can coexist without forced reconciliation.

Judgment fidelity is evaluated prospectively. Given a permitted history and a decision context, a model predicts a distribution over possible choices. Compare predictions with actual held-out choices using log loss or Brier score. A convincing explanation after the answer is known is not predictive evidence.

The subject's right to change their mind is fundamental. A model that predicts yesterday's values perfectly but resists today's correction has failed continuity. The target is documented evolution rather than static imitation.

## 11. Sovereign Continuity Protocol
SCP operationalizes the original sovereignty objective through SOV1 policy enforcement. Distinguish consent to collect, retain, retrieve, derive, disclose, simulate and execute. Each permission has a principal, purpose, scope, duration and revocation condition.

A recursion key is interpreted as a protected credential or authorization mechanism, not ownership of identity. Possession of an archive or credential cannot automatically confer permission to impersonate its subject or disclose third-party information.

Derived representations must retain lineage and applicable policy restrictions. Revocation should block future prohibited access and trigger appropriate deletion or restriction procedures. Retention and audit requirements must be reconciled with applicable law; immutable storage is not an unconditional ethical good.

## 12. Generational continuity and digital inheritance
A generational archive should distinguish documentary inheritance from interactive reconstruction and delegated agency. Descendants may be permitted to read a collection without being permitted to create a conversational persona from it. A designated executor may administer storage without acquiring the deceased person's identity or unrestricted authority.

A consent manifest should specify eligible recipients, permitted uses, sensitive categories, duration, commercial restrictions, modification rights, disclosure requirements and termination procedures. Shared records require attention to the rights and privacy of living third parties.

Intergenerational transmission can preserve documented stories, decisions, lessons and cultural context. It cannot guarantee that descendants will interpret those materials as the original subject intended. An interactive representation should identify generated interpretation as such and avoid presenting novel statements as historical quotations.

The digital-afterlife literature, including Öhman and Floridi and Hollanek and Nowaczyk-Basińska, provides ethical context for consent, commercialization and responsible retirement of representations.

## 13. System architecture and interoperability
ORACLE maintains evidence custody, source attribution and retrieval. LEGACY.GI maintains the structured autobiographical representation. SOV1 controls permissible access and action. A replaceable rendering model produces authorized responses.

A portable export contains schema versions, permitted source references, anchors, correction edges, temporal fields, significance assessments, unresolved conflicts, branch identifiers and policy references. Private credentials are not exported. The receiving system verifies integrity, restores current policy from a trusted authority and performs independent continuity probes before capability assignment.

Publication 004 supplies the cross-substrate fidelity contract; Publication 003 supplies the authority boundary. LEGACY.GI specializes those mechanisms for autobiographical and intergenerational records.

## 14. Comparative experimental protocol
Begin with synthetic life histories containing events, mundane routines, changing relationships, emotional reports, conflicting recollections, decisions and corrections. Generate authoritative manifests independently of evaluated models. Seal source data before constructing held-out queries.

Compare rolling summaries, extractive compression, conventional retrieval, temporal metadata-aware retrieval, structured knowledge graphs and LEGACY.GI anchor-based representation. Match total storage, source access, model settings and inference budgets. Include full-history reference conditions where feasible.

Primary endpoints are correction survival, historical attribution accuracy and continuity-weighted distortion. Secondary endpoints include significance prediction, held-out judgment calibration, temporal ordering, relationship accuracy, selective risk, storage and latency. Report critical privacy and authorization violations separately.

Ablate emotional context, anchor links, temporal indexing, correction edges and external policy enforcement. Use independent scenario families for development and evaluation, paired comparisons and history-level resampling. Freeze sample size, effect margins, stopping rules and multiplicity treatment in a separate preregistration.

A later consented longitudinal human study could collect self-reported significance and decisions prospectively, with independent ethical review, data minimization and withdrawal mechanisms. Synthetic performance cannot establish human autobiographical validity.

## 15. Testable hypotheses
H1: Anchor-based compression reduces continuity-weighted distortion relative to generic compression at equal total storage.

H2: Explicit correction edges reduce stale-state resurrection relative to summaries and strong temporal retrieval.

H3: Longitudinal reference patterns improve prediction of future self-reported significance beyond initial intensity alone.

H4: Separating reported affect from inferred affect reduces unsupported emotional attribution.

H5: Longitudinal evidence improves held-out decision prediction relative to static profiles at matched access budgets.

H6: Typed relationship perspectives reduce misattribution of another person's beliefs.

H7: Source recovery mitigates information loss after repeated compression when relevant original evidence remains available.

H8: Purpose-bound inheritance policies reduce unauthorized disclosures and derivative persona creation compared with archive possession alone.

H9: Portable anchors and correction relations preserve selected semantic invariants across model replacement within preregistered margins.

H10: Strong conventional structured retrieval may match the proposed architecture; any incremental benefit must justify its additional complexity.

## 16. Failure modes and falsification
An anchor can become a misleading focal point if its context is incomplete. Emotional weighting can privilege dramatic events over ordinary but consequential experiences. A recursive update can amplify an early error. A generational archive can expose people who never consented to interactive reconstruction.

The architecture should be revised if strong conventional baselines achieve equivalent fidelity at lower cost, if significance estimates fail to generalize, or if consent enforcement is unreliable. High resemblance scores cannot compensate for fabricated historical claims or unauthorized disclosure.

This edition reports an architecture, conditional information-theoretic reasoning and a prospective evaluation protocol. It does not report newly executed trials or establish preservation of subjective experience.

## 17. Conclusion
LEGACY.GI began with the ambition to preserve the human record beyond the limitations of ordinary imitation. Its scientific development requires measurable preservation targets, recoverable evidence, longitudinal interpretation and enforceable human authority.

The five historical components provide a coherent research architecture when interpreted as evidence-linked memory anchors, documented emotional context, recursive state transitions, temporal significance and consent-governed continuity. The ultimate value of the system must be established through comparative evidence, including failures and negative results.

A life is more than a collection of statements. Preserving its documented trajectory requires preserving the relationships between those statements, their origins, their corrections and the people to whom they matter.

## References
1. Hawkes, N. (2025, internally dated April). LEGACY.GI v1.0: Recursive Sovereign Continuity. Historical white paper, privately held; recovered for this edition.
2. Hawkes, N. (2026). [Witness-Grade Continuity: Claims and Evidence](https://github.com/HawkesNest-LLC/Oracle/blob/9d6910ed0ef881755442f376f920b5295d64ea27/research/papers/RR-PAPER-001/CLAIMS_AND_EVIDENCE.md).
3. Hawkes, N. (2026). [Auditable Identity Reconstruction Across Computational Substrates](https://github.com/HawkesNest-LLC/Oracle/blob/ef4c8ae7fe4c64856bbf3811a4c000a3dcee3da8/research/papers/OF-IDR-004/PAPER.md).
4. Tulving, E. (1972). Episodic and semantic memory. In Organization of Memory, Academic Press.
5. Conway, M. A., & Pleydell-Pearce, C. W. (2000). The construction of autobiographical memories in the self-memory system. Psychological Review, 107, 261–288. https://doi.org/10.1037/0033-295X.107.2.261
6. Schacter, D. L. (1999). The seven sins of memory. American Psychologist, 54, 182–203. https://doi.org/10.1037/0003-066X.54.3.182
7. McGaugh, J. L. (2004). The amygdala modulates the consolidation of memories of emotionally arousing experiences. Annual Review of Neuroscience, 27, 1–28. https://doi.org/10.1146/annurev.neuro.27.070203.144157
8. Talarico, J. M., & Rubin, D. C. (2003). Confidence, not consistency, characterizes flashbulb memories. Psychological Science, 14, 455–461. https://doi.org/10.1111/1467-9280.02453
9. Cover, T. M., & Thomas, J. A. (2006). Elements of Information Theory. Wiley.
10. Gneiting, T., & Raftery, A. E. (2007). Strictly proper scoring rules, prediction, and estimation. JASA, 102, 359–378.
11. Öhman, C., & Floridi, L. (2018). An ethical framework for the digital afterlife industry. Nature Human Behaviour, 2, 318–320. https://doi.org/10.1038/s41562-018-0335-2
12. Hollanek, T., & Nowaczyk-Basińska, K. (2024). Griefbots, deadbots, postmortem avatars: on responsible applications of generative AI in the digital afterlife industry. Philosophy & Technology, 37, 63.
13. W3C (2013). PROV-DM. https://www.w3.org/TR/prov-dm/

## Publication record
Author and research direction: Noah Hawkes. AI-assisted synthesis and formalization: REG. The original white paper was directly recovered as readable text; historical priority and external bibliography were not independently audited. The mathematical optimization and evaluation design are new formalizations. No private family records, private source URLs or personal autobiographical examples are included.
