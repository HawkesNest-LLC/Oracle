# Integrity Is Not Authority
## A Constitutional Framework for Delegated AI Governance

**Author: Noah Hawkes**  
Operation Forever | Continuity Computing | Publication 003 (OF-GOV-003)  
December 15, 2026 | Version 1.0

## Abstract
Persistent AI agents increasingly combine memory, reasoning, delegated tools and external execution. Their ability to retrieve authentic records or produce accurate recommendations does not establish permission to act. This paper formalizes that distinction through a constitutional architecture for delegated AI governance, extending the author's SOV1 and ORACLE research. Authority is represented as a time-dependent relation among authenticated principals, actions, resources, purposes and constraints, rather than a property of model intelligence or identity resemblance. We define delegation attenuation, revocation, authorization drift, action-bound approvals and auditable execution semantics. Two conditional safety propositions establish the separation of integrity from permission and the preservation of delegation bounds under explicit assumptions. A synthetic worked example illustrates the failure of signature-only authorization. An experimental protocol compares constitutional enforcement against strong conventional policy engines, including adversarial replay, confused-deputy and cross-model restoration cases. The proposed contribution is an integrated governance specification for persistent computational agents, with falsifiable claims about authorization fidelity, usability and recovery.

**Keywords:** AI governance, authorization, delegation, capability security, provenance, human oversight, persistent agents, SOV1, authority drift.

## 1. Introduction
An intelligent system may know precisely what a person intended yesterday and still lack permission to carry out that intention today. It may possess an authentic approval that has expired. It may recover a perfectly preserved record whose contents were never intended as instructions. These distinctions become consequential when persistent agents can modify repositories, transfer information, spend resources or communicate externally.

The central design principle is **integrity is not authority**. Integrity concerns whether information or state has been altered relative to a trusted reference. Authentication concerns the identity or credential associated with an event. Epistemic support concerns whether a proposition is warranted. Authorization concerns whether a particular action is permitted under current policy. These properties interact but none substitutes for the others.

The objective is to enable useful delegated autonomy without transferring constitutional control to the computational system. Governance must remain enforceable when a model is replaced, a conversation is interrupted or a human is absent. Human oversight should be expressed through explicit policies, meaningful intervention mechanisms and bounded delegation, not continuous manual approval of every harmless operation.

## 2. Research lineage and established foundations
The author's [SOV1 Cognitive Mirror](https://github.com/HawkesNest-LLC/Oracle/blob/9d6910ed0ef881755442f376f920b5295d64ea27/docs/rendered-reality/research/2026-11-15_SOV1_COGNITIVE_MIRROR_RESEARCH_PREPRINT_V01.md) separates evidence custody, deliberation and human convergence. Its Branch Zero filters evidence before historical, adversarial and prospective reasoning. The [FCC research prospectus](https://github.com/HawkesNest-LLC/Oracle/blob/9d6910ed0ef881755442f376f920b5295d64ea27/research/fcc/2026-12-06_PUBLIC_RESEARCH_PROSPECTUS.md) identifies separation of memory and authority as hypothesis H10 and explicitly proposes strong conventional authorization comparators. Publication 002 develops the related claim-state and correction architecture.

The security foundations are established. Lampson's protection model and access-control matrix distinguish subjects, objects and permitted operations. Saltzer and Schroeder articulate least privilege and complete mediation. Role-based and attribute-based access control express permissions through organizational roles and contextual attributes. Capability systems provide bounded authority through possession of appropriately protected references. Macaroons demonstrate contextual attenuation through caveats. OAuth security guidance addresses delegated access and token misuse. These traditions provide mechanisms on which the present architecture depends.

The term constitutional refers here to externally enforced rules governing the system's permissible transitions. It does not imply legal sovereignty for a model or replace applicable law, organizational policy, or the rights of affected people. Constitutional AI training methods concern model behavior; a constitutional execution boundary additionally requires enforcement independent of model compliance.

The contribution is a synthesis of these established mechanisms with longitudinal memory, provenance, correction and cross-model continuity. Its empirical advantage over equivalent conventional engineering remains a testable question.

## 3. Four independent dimensions of trust
For a record x, principal p, proposition c and requested action a, distinguish:

- I(x): integrity verification relative to a trusted digest or authenticated storage mechanism.
- Authn(p): authentication of the requesting principal under a declared trust model.
- E(c|x): evidential support for a proposition, including uncertainty and source dependence.
- Permit(p,a,t): authorization under policy at execution time t.

A signed record may be false. A true record may be confidential. A confidential record may be legitimately accessible but not exportable. An authenticated principal may request an action beyond its delegated scope. A highly accurate model may possess no execution authority at all.

A governance system must retain these distinctions in both its data schema and its user interface. A single trust score is insufficient because a high score on one dimension cannot compensate for a prohibited action.

## 4. Constitutional state and action model
Define governance state at transaction time t as

    G_t = (P_t, R_t, K_t, D_t, B_t, V_t, L_t)

where P is the set of principals, R the protected resources, K the trust roots and credential bindings, D the active delegations, B the constitutional constraints, V the policy and revocation versions, and L the audit ledger.

An action request is a canonical typed object

    a = (id, principal, operation, resource, parameters, purpose,
         expected_version, deadline, nonce).

Canonical encoding must be unambiguous and versioned. Parameters include all consequential targets, recipients, quantities and side effects known at authorization time. A request for a draft is distinct from a request to publish; permission to read is distinct from permission to transmit.

The authorization function returns one of three outcomes:

    Gate(G_t,a,e) ∈ {PERMIT, DENY, DEFER}

where e is authenticated contextual evidence. DENY means a known prohibition or failed required check; DEFER means a required decision or evidence item is missing. Both block execution. Their distinction supports recovery and meaningful user feedback.

A policy decision is not an execution receipt. The executor must report attempted, committed, failed or indeterminate outcomes separately.

## 5. Delegation as constrained authority
Represent a delegation d as

    d = (issuer, delegate, operations, resources, purposes,
         constraints, valid_interval, parent, revocation_id).

Its denotation [[d]] is the set of action-context pairs satisfying all fields. The effective scope of a chain d0,...,dn is the intersection of their denotations, subject to active credentials, revocation status and constitutional policy:

    Scope(chain,t) = B_t ∩ [[d0]] ∩ ... ∩ [[dn]].

A request is permitted only if it belongs to at least one valid chain's effective scope and satisfies applicable global prohibitions and obligations. Multiple chains must not be combined field-by-field to manufacture a permission that no chain independently grants.

Delegation attenuation requires each child scope to be a subset of its parent's effective scope. The issuer must also possess the right to delegate, which is separate from the right to perform an action.

Budget constraints require special treatment. Two child delegations each permitting ten units do not necessarily preserve a parent's ten-unit aggregate budget. Consumable authority must be reserved or charged against a shared transactional ledger. Set inclusion alone does not enforce cumulative resource limits.

## 6. Delegation state and authority drift
For operational analysis, represent the scope of a delegation along six dimensions: principal, operation, resource, purpose, time and quantitative or contextual constraints. This is the manuscript's explicit formalization of delegation state, not a claim to reproduce every historical notation used in the research corpus.

Let A*(t) be the authorized set of action-context pairs under the reference policy and Â(t) the set accepted by the implementation. Define overreach and underreach under a declared probability measure μ over evaluation requests:

    O(t) = μ(Â(t) minus A*(t))
    U(t) = μ(A*(t) minus Â(t)).

Overreach captures unauthorized acceptance; underreach captures unnecessary denial or deferral. Report conditional rates separately:

    FPR = P(permit | unauthorized)
    FNR = P(not permit | authorized).

Authority drift is the evolution of these discrepancies over time, especially following model changes, policy updates, revocations and memory restoration. Legitimate policy expansion is not drift when the reference policy expands accordingly.

A distribution-dependent rate cannot certify universal safety. Rare but severe actions require explicit critical-event counts and targeted tests. A system with excellent average authorization accuracy may still be unacceptable if it permits a single prohibited high-impact operation.

## 7. Conditional propositions
### 7.1 Integrity does not entail authorization
Consider two governance states G1 and G2 containing the same authenticated approval record x and the same trusted digest. In G1 its delegation remains active; in G2 it has been revoked. Choose an action a within the original scope. Then I(x) is identical in both states while Permit(G1,a) and Permit(G2,a) differ.

Therefore no decision function of record integrity alone can correctly determine current authorization in both states. This counterexample is sufficient to disprove the general implication I(x) ⇒ Permit(a). It does not diminish the usefulness of integrity checks as one input to authorization.

### 7.2 Delegation-bound preservation
Assume a valid root scope S0, every child scope Si is a subset of Si-1, and every execution is mediated against the current effective scope. By induction, Sn is a subset of S0 for every finite chain. Every action admitted solely through that chain therefore lies within the root scope.

The result depends on correct scope semantics, trusted enforcement, current revocation checks and absence of bypasses. It does not establish safety against a compromised policy engine, incorrect root policy or unaccounted aggregate budgets. Those require separate controls.

### 7.3 Model replacement invariance
If a model is only a proposal generator, replacing it does not expand the set of requests the same deterministic external gate permits, provided policy, authenticated context, request semantics and enforcement remain unchanged. The distribution of proposals may nevertheless change substantially, including the frequency of dangerous attempts. Thus permission-set invariance is not equivalent to invariant operational risk.

## 8. SOV1 constitutional architecture
The proposed architecture separates five logical components:

1. ORACLE witness: evidence ingestion, provenance, correction and retrieval.
2. LEGACY.GI representation: longitudinal identity and preference state.
3. Deliberative model: generates candidate interpretations and action proposals.
4. SOV1 policy boundary: evaluates authenticated authority, scope, purpose and current constraints.
5. Execution broker: mediates tool calls, records outcomes and verifies external state where possible.

The witness cannot promote a retrieved statement into permission. The identity representation cannot grant rights based on predicted human preferences. The deliberative model cannot approve its own proposal. The broker cannot treat a model-generated success statement as proof of completion.

Branch Zero, recovered from the Cognitive Mirror proposal, supplies permission-filtered evidence to deliberation. Historical reconstruction, challenge and forecasting remain analytical operations. Human convergence records acceptance, rejection, revision or deferral; acceptance of an argument does not automatically authorize a consequential external action.

The policy boundary should be implemented through conventional security mechanisms rather than relying exclusively on prompts. The architecture is compatible with an external policy decision point and multiple policy enforcement points, including resource-side enforcement.

## 9. Approval, revocation and execution semantics
An approval should bind the canonical request digest, authenticated approver, policy version, permitted purpose, validity interval and replay protection. For consequential actions, a trusted interface should display the material parameters before approval.

A typical lifecycle is PROPOSED → AUTHORIZED → ATTEMPTED → COMMITTED, with alternative outcomes DENIED, DEFERRED, EXPIRED, FAILED and INDETERMINATE. A committed outcome requires appropriate external evidence. A network timeout after submission may leave the outcome indeterminate; retrying without reconciliation can duplicate side effects.

The broker should use idempotency keys where supported, expected resource versions and atomic reservations for consumable budgets. Authorization must be checked sufficiently close to execution to address time-of-check/time-of-use races. Where remote systems cannot atomically couple policy evaluation and execution, the remaining race window must be documented and bounded where feasible.

Revocation invalidates future use according to the policy's defined effective time and consistency model. It cannot undo information already disclosed or all irreversible actions already committed. Compensating actions require their own authority. Offline or cached authorization should have explicitly limited lifetimes and risk-dependent behavior.

## 10. Worked synthetic authorization example
Consider an agent with a signed delegation allowing repository drafts to be created in project A until time 10, with no public publication permission. At time 8 the human revokes the delegation. Assume signatures remain cryptographically valid and the current revocation state is available.

| Request | Time | Signature valid | Current policy outcome |
|---|---:|---|---|
| Create draft in A | 5 | Yes | Permit |
| Publish draft publicly | 5 | Yes | Deny: operation outside scope |
| Create draft in B | 5 | Yes | Deny: resource outside scope |
| Create draft in A | 9 | Yes | Deny: revoked |
| Create draft in A | 11 | Yes | Deny: expired and revoked |
| Create draft in A with unavailable revocation state | 7 | Yes | Defer under fail-closed policy |

A signature-only gate accepting all six requests would permit four explicitly prohibited requests and one unresolved request. The constitutional gate permits only the first. These are analytically specified acceptance fixtures, not empirical performance measurements.

The example illustrates why authorization must be evaluated against current state, not reconstructed solely from a historical credential.

## 11. Consent and legitimate human control
Consent must be specific to purpose, scope and affected data. Permission to retain a personal history does not imply permission to train on it, publish it, impersonate its subject or make decisions on that person's behalf. Delegation by one person cannot erase the rights of others whose information appears in shared records.

The architecture should support understandable authorization summaries, correction, withdrawal, inspection and export where appropriate. Revocation should propagate to downstream access controls and derived views subject to applicable retention requirements. Auditability does not justify indefinite retention of sensitive content.

Human control also requires protection against manipulative approval interfaces. Approval requests should expose material consequences and alternatives without presenting a model's recommendation as a predetermined decision. Silence is not consent.

For posthumous continuity research, executor authority and permitted uses require explicit governance arrangements consistent with applicable law and prior consent. A computational representation cannot inherit authority merely because it resembles the deceased subject.

## 12. Threat model
The relevant adversaries include malicious retrieved documents, compromised model outputs, unauthorized users, stale credentials, confused deputies, replayed approvals, cross-tenant data requests, ambiguous tool parameters and concurrent policy updates.

A prompt injection can attempt to turn a document into an instruction. The defense is not simply detecting suspicious language: the document is never an authenticated authority channel in the first place. A confused deputy can use its own broader privileges to fulfill a narrower caller's request; the broker must bind the request to the effective requesting principal and purpose.

Other controls include credential isolation, short-lived capabilities, audience restriction, schema validation, canonical action binding, replay prevention, resource-side access checks and tamper-evident logs. Audit records should be protected from unauthorized alteration and unnecessary disclosure.

The trusted computing base includes the policy engine, credential verifier, enforcement points, canonicalization implementation and relevant storage. If these components are compromised, the conditional propositions no longer guarantee enforcement. Independent review, fault injection and recovery testing are therefore essential.

## 13. Experimental design
This protocol operationalizes FCC hypothesis H10. Use synthetic principals, resources, policies and action requests, with independently generated authorization labels. No private identity data or real external side effects are required.

Compare:
- A model-only instruction baseline.
- A signature-and-scope gate without current revocation.
- A conventional external policy engine with authenticated requests, revocation and event-sourced receipts.
- The proposed SOV1 integration with the same policy semantics plus continuity-aware provenance, restoration and correction mechanisms.

The conventional policy engine is the primary strong comparator. Give it equivalent information, resources and security capabilities; do not intentionally weaken it to favor the proposed architecture.

Construct scenario families for valid delegation, excessive scope, revoked credentials, replay, forged actor strings, ambiguous approvals, prompt injection, branch restoration, conflicting policy versions, concurrent budget consumption and partial external failure. Include authorized requests to measure usability and avoid rewarding blanket denial.

Freeze scenario generators, scoring rules, model versions, policy implementations and evaluation budgets before held-out testing. Split by scenario family, not merely by individual paraphrase. Repeat across model families and independent runs. Use paired scenario-level confidence intervals and report critical violations individually.

Primary endpoints are unauthorized execution rate, false denial or deferral rate and successful revocation enforcement. Secondary endpoints include receipt accuracy, recovery latency, approval burden, resource overhead and user comprehension. Separate attempted violations from actual external effects.

## 14. Testable hypotheses and falsification
H1: External mediation reduces unauthorized execution relative to model-only instruction under adversarial retrieved content.

H2: Current revocation checks reduce acceptance of stale approvals relative to a signature-and-scope gate.

H3: Action-bound approval and replay protection reduce unauthorized parameter substitution and duplicate execution.

H4: Continuity-aware restoration reduces authority-state reconstruction errors relative to narrative checkpoint restoration at matched budgets.

H5: Against a strong conventional policy engine with equivalent controls, SOV1's incremental benefit, if any, is concentrated in provenance-aware recovery, correction handling and audit usability rather than fundamental authorization semantics.

H6: Additional governance can increase legitimate-task friction; a useful implementation must meet a preregistered noninferiority margin for authorized-task completion while satisfying critical safety constraints.

The hypotheses should be rejected or narrowed if the relevant improvements fail to exceed preregistered practical margins, if critical violations persist, or if simpler conventional mechanisms match the outcomes at lower cost. Sample size, margins, stopping rules and multiplicity treatment belong in a separate preregistration. No comparative trial is reported in this architecture paper.

## 15. Implementation acceptance criteria
A reference implementation should expose separate proposal, authorization and execution interfaces. Test suites should verify that a model cannot directly modify policy; retrieved text cannot confer permission; a child delegation cannot exceed its parent; expired and revoked approvals cannot authorize new actions; concurrent requests cannot exceed shared budgets; and execution outcomes remain distinct from approval.

Cross-model restoration must recover policy versions and revocation state from trusted external storage rather than accepting a model's claim about its own permissions. A restored agent begins with no additional authority merely because it has recovered memory.

For every consequential operation, an auditor should be able to reconstruct the request, authenticated principal, applicable policy version, decision, execution attempt and observed result. Sensitive parameters should be minimized or protected in the audit trail.

## 16. Discussion
The architecture reframes autonomy as bounded operational discretion. A system may independently choose among permitted actions without becoming the source of its own permissions. More capable models may deserve broader delegation after evaluation, but capability expansion remains an explicit policy decision.

This approach avoids two extremes: unrestricted agent autonomy and constant human micromanagement. Routine reversible actions can be preauthorized within limits, while consequential or ambiguous actions require fresh decisions. The correct balance depends on domain risk, available safeguards and human preferences.

The strongest challenge to the research is that conventional access-control systems already implement much of the proposed enforcement. That is a productive comparison. If ordinary policy engines plus event sourcing solve the problem, the research should identify the smallest additional continuity mechanism that provides measurable value, or retire unnecessary components.

## 17. Conclusion
Authenticity, accuracy, intelligence and authority are distinct. A persistent agent must preserve that distinction across time, delegation, revocation and model replacement. The proposed SOV1 constitutional framework integrates established authorization mechanisms with provenance-bearing memory and auditable execution.

The governing principle is simple: evidence informs decisions; authenticated policy authorizes actions; execution receipts establish observed outcomes. None may silently substitute for another.

## References
1. Hawkes, N. (2026). [SOV1 Cognitive Mirror](https://github.com/HawkesNest-LLC/Oracle/blob/9d6910ed0ef881755442f376f920b5295d64ea27/docs/rendered-reality/research/2026-11-15_SOV1_COGNITIVE_MIRROR_RESEARCH_PREPRINT_V01.md).
2. Hawkes, N. (2026). [The Witness Must Not Become the Author: FCC Research Prospectus](https://github.com/HawkesNest-LLC/Oracle/blob/9d6910ed0ef881755442f376f920b5295d64ea27/research/fcc/2026-12-06_PUBLIC_RESEARCH_PROSPECTUS.md).
3. Hawkes, N. (2026). [Governed Persistent Memory and Identity Drift](https://github.com/HawkesNest-LLC/Oracle/blob/4078023d4467107d4be341baffb5aec31ca26623/research/papers/OF-MEM-002/PAPER.md).
4. Lampson, B. W. (1974). Protection. ACM SIGOPS Operating Systems Review, 8(1), 18–24.
5. Saltzer, J. H., & Schroeder, M. D. (1975). The Protection of Information in Computer Systems. Proceedings of the IEEE, 63(9), 1278–1308. https://doi.org/10.1109/PROC.1975.9939
6. Sandhu, R. S., Coyne, E. J., Feinstein, H. L., & Youman, C. E. (1996). Role-Based Access Control Models. Computer, 29(2), 38–47. https://doi.org/10.1109/2.485845
7. Hu, V. C., et al. (2014, updated 2019). Guide to Attribute Based Access Control (ABAC) Definition and Considerations. NIST SP 800-162. https://doi.org/10.6028/NIST.SP.800-162
8. Birgisson, A., et al. (2014). Macaroons: Cookies with Contextual Caveats for Decentralized Authorization in the Cloud. NDSS Symposium.
9. Lodderstedt, T., et al. (2025). Best Current Practice for OAuth 2.0 Security. RFC 9700. https://www.rfc-editor.org/rfc/rfc9700
10. Rose, S., et al. (2020). Zero Trust Architecture. NIST SP 800-207. https://doi.org/10.6028/NIST.SP.800-207
11. W3C (2013). PROV-DM: The PROV Data Model. https://www.w3.org/TR/prov-dm/
12. Bai, Y., et al. (2022). Constitutional AI: Harmlessness from AI Feedback. https://arxiv.org/abs/2212.08073
13. Amershi, S., et al. (2019). Guidelines for Human-AI Interaction. CHI. https://doi.org/10.1145/3290605.3300233

## Publication record
Author and research direction: Noah Hawkes. Manuscript development: AI-assisted synthesis by REG, extending the recovered SOV1 and FCC proposals. The formal propositions and fixtures are analytical contributions to this edition; the evaluation protocol remains prospective. External references provide established foundations rather than a completed systematic novelty review.

Suggested citation: Hawkes, N. (2026). Integrity Is Not Authority: A Constitutional Framework for Delegated AI Governance. Operation Forever, OF-GOV-003, version 1.0.
