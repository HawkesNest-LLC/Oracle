# RR-HOME-001 | The Return Test

**Preregistration working draft v0.2 | 2026-11-29, America/Chicago**  
**Authorial authority:** Noah Alexander Hawkes (Noah.Physical)  
**Research program:** Rendered Reality, Continuity Frontier  
**Status:** CANDIDATE / NOT PREREGISTERED / NO HUMAN STUDY / NOT CANON  
**Basis:** Earlier v0.1 protocol authored in the active conversation; Gemini's 2026-11-29 v0.2 engineering handoff and program-wide P2 instructions. No claim of independent access to Gemini's complete original engineering specification.

## 1. Primary question and scope

Does causally coherent persistence across repeated virtual-environment visits increase **spatial presence** independently of audiovisual visual realism? Causal continuity concerns recorded actions, objects, remembered interactions, relationship histories and the reasons changes occurred. It does not require sentient NPCs, consciousness transfer, full-dive interfaces or personal-memory reconstruction.

**Conservative outcome bar:** The Igroup Presence Questionnaire (IPQ) Spatial Presence subscale is a published presence measure; it is **not** validated as a direct measure of a new construct called 'inhabitation.' A statistically positive score contrast is evidence of a bounded effect on spatial presence, not proof that participants 'lived' in the world, or that continuity supersedes all graphics. Newly authored 'returning home' items are exploratory and must not replace the preregistered primary endpoint. Validate the linguistic version, licensing/administration conditions, scoring, and scale reliability in the actual participant population before enrollment.

## 2. Four conditions and equivalence fence

Randomized 2 x 2 between-subjects allocation, repeated observations at S1-S4:

| World | Visual realism | Cross-session continuity | Across-visit behavior |
|---|---|---|---|
| A | HIGH | HIGH | Restores canonical causal world history |
| B | HIGH | LOW | Clean high-quality reset; no last-session retention |
| C | LOW | HIGH | Restores exactly the same canonical causal rules as A |
| D | LOW | LOW | Clean high-quality reset; no last-session retention |

Same world topology, story length, choices, interactable object count, quest/interaction affordances, NPC competence, difficulty, response-time targets and comparable rewards in all conditions. Only the presentation pipeline and between-session state policy vary. Each participant has a private randomized world instance; no cross-participant contamination.

**Worlds B/D novelty-matching equivalence rule:** Low continuity means no persistence between visits, NOT defective memory within a visit. NPCs accurately follow the current-session transcript, remember current-session names and actions, and respond without glitches. Reset worlds receive matched quantities of well-produced, history-independent new content so high-continuity worlds do not simply win because they offer more novelty or story content. Predefine stimulus templates and equivalence thresholds for event count, interaction opportunity, response latency, reward and task difficulty; blind usability raters verify conditions prior to enrollment. If matching fails, treat the human result as confounded, regardless of outcome direction. Do not secretly suggest to any participant that the reset-world NPCs remember previous visits.

HIGH/LOW realism must be an actual implemented visual manipulation, not a configuration string. A successful synthetic ledger by itself cannot validate visual equivalence or the manipulation.

## 3. Session schedule

- S1 Day 1: onboarding, first interaction, first IPQ, novelty and usability assessment.
- S2 Day 4: first return and prespecified tasks, second IPQ.
- S3 Day 8: additional controlled interactions, third IPQ.
- S4 Day 15: return, fourth IPQ, source-aware history test and exploratory home/familiarity measures.

Aim for 20 minutes of controlled play per session, followed by brief assessments. Record actual time, device state, breaks, sickness, and deviations. This is a proposed schedule and not an established required exposure dose.

## 4. Hypotheses, estimands and analysis

**H1, primary:** Mean S4-minus-S1 change in IPQ Spatial Presence is more positive in high-continuity (A+C) than low-continuity (B+D), averaged over visual realism.

**H2, secondary:** C (low realism / high continuity) exceeds B (high realism / low continuity) in S4 spatial presence. H2 varies both factors and therefore does NOT isolate the individual causal effect of continuity.

**H3, exploratory:** The impact of visual realism on spatial presence attenuates across repeated visits; this interaction must be estimated rather than assumed.

Main analysis: mixed-effects model or equivalently preregistered marginal-effects model with factors `continuity`, `realism`, `session`, and their interactions, participant-level effects, and confidence intervals. Fix the exact formula, coding, contrasts, multiple-comparison plan, alpha, minimum relevant effect, and power-derived sample size before enrollment; none are set by the current draft. Do not claim formal preregistration yet.

Engineering endpoints such as undocumented object changes and false NPC memories must be analyzed separately from human psychology scores. Measure frame latency, downtime, task difficulty, visibility and cognitive effort as potential confounders.

## 5. Missing data and attrition, explicitly including Day 15

Record every randomized participant and whether S1, S2, S3 and S4 were completed. Summarize session-specific dropout rates and reasons, by condition. Explicitly check whether an S4 absence is associated with condition, earlier presence, cybersickness, frustration or inability to schedule a Day 15 appointment.

**Primary analysis population:** All randomized participants with at least one valid post-exposure primary-outcome observation, analyzed in their assigned condition, using prespecified likelihood-based repeated-measures methods under a missing-at-random assumption conditional on observed values and covariates. This is not a claim that the missing-at-random assumption holds.

**Sensitivity analyses:** (a) complete cases; (b) prespecified multiple-imputation analysis using treatment arm, earlier IPQ, nausea, engagement and observed follow-up; (c) pattern-mixture or delta-adjusted missing-not-at-random scenarios representing worse S4 outcomes among dropouts. Show tipping points where H1 conclusion changes. Do not use last-observation-carried-forward as the default; do not impute zero presence or invent missing response data. Establish rules for missed visits, rescheduling windows, protocol deviations and withdrawal before enrollment.

**Interpretation stop:** If attrition is substantially imbalanced, the missing-data assumptions are not defensible, or conclusions reverse under modest plausible sensitivity values, the result is inconclusive regardless of unadjusted significance. Set the numerical thresholds in a finalized statistical analysis plan before enrolling humans.

## 6. Source-monitoring and epistemic safety

Use exclusively synthetic NPC identities and fictional histories. Present NPC testimony as testimony, not objective history. Do not use real autobiographical memories or source footage in RR-HOME-001. Any later personal-memory cueing experiment requires an independent ethics protocol and safeguards against source confusion and false-memory acceptance.

## 7. Prerequisite engineering controls

Before participant enrollment:

- Freeze baseline, canonical event schema and event-order rules.
- Demonstrate T1 replay/live parity, T2 persistent cold restart, T3 clean reset with within-session competence, and T4/T4a-T4e epistemic and corruption rejection.
- Implement and separately measure T5 visual/frame/latency parity across actual rendered experiences, and T6 blinding/export leakage risk.
- Treat hash checks as bounded evidence of reproducibility. Without an externally trusted anchor, a malicious operator could rewrite both chain and checkpoint.
- Adversarially test item provenance, claim-versus-fact classification and knowledge boundaries. Ensure that event logs never silently elevate a character claim into historical truth.

The local 2026-11-29 Gate 1 engine has 13 explicit event fields. Gemini's *summary* says nine fields plus epistemic_class. Full schema reconciliation is pending; the local synthetic test result is not a certificate of full v0.2 conformity.

## 8. Conditions for valid interpretation and release

The study fails manipulation validity if B/D have within-session failures, A/C contain extra unrewarded lore or encounters, visuals are not truly different, or tasks/latency systematically favor one condition. A positive result without attrition checks, validity evidence and credible controls is **not** a confirmed result. An inconclusive/null result is reportable without reinterpretation.

Before human testing: independent ethics review as applicable, participant informed consent, withdrawal protocol, safety monitoring for cybersickness, privacy controls, preregistration, locked analysis, and pilot-based statistical planning.

Reproducibility packet: source hashes, system/dependency versions, screenshots/video of actual visual manipulation, event logs, deidentified raw outcome tables, protocol deviations, test commands, results, statistical code, negative results, and artifact hashes. Publish only public-safe synthetic artifacts; no private family records or unpublished creative canon.

## 9. Approval and state

This document is a **candidate update** from the v0.1 conversation draft. It has **not** been preregistered, submitted for ethics review, run on participants, peer-reviewed, or promoted to canon. Noah.Physical retains promotion and human-research authorization authority.

**Decision gate:** Resolve the Gemini/local event-schema discrepancy, build an actual visual manipulation, run T5/T6, finalize statistical thresholds and ethics documentation before recruiting humans.
