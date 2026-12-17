# Novelty reassessment

Status: DRAFT, not approved, not canon. Date: 2026-12-16. Author and authority: Noah Alexander Hawkes. Drafted by: Claude (Anthropic) under Directive 007. The published v1.0 manuscript is unchanged.

Targeted search on 2026-12-16, not a systematic review and not a patent opinion. The four 2026 papers were read through an automated page reader; the survey was read only in part.

**Finding: the storage, correction, provenance and authority mechanisms are not new. The remaining case for novelty rests on tests nobody has been shown to run yet.**

| Capability | Relational database | Event sourcing | Temporal agent memory | 2026 governed memory | Left for Operation Forever |
|---|---|---|---|---|---|
| Value then and now | SQL:2011 application time | Replay | Zep | Xu | None |
| What was known then | SQL:2011 system versioning | Replay to a date | Zep records ingestion time | Xu | None |
| Corrections and retractions | Rows plus end dates | Compensating events | Edge invalidation | Xu | None |
| Unresolved conflict shown | Simple query | Simple fold | Not checked | Xu | None |
| Source binding | Foreign key | Event identity | Links to source episodes | Xu, Salas | None |
| Memory is not authority | Roles, triggers, policy engine | External policy | Not checked | Louck, Salas; CaMeL (2025) | None in principle |
| Revocation applies to reads and past-state queries | Views (tested in v2) | Filter at replay | Not checked | Xu: no revival in historical reads | None |
| Receipts for actions | Check constraint | Native | Not checked | Salas | None in principle |
| Dependence among corroborating witnesses | Not built in | Not built in | Not checked | Louck names it as an unsolved limit | **Open** |
| Recovery tested against informed guessing | Not applicable | Not applicable | Not found in this search | Not found in this search | **Open** |
| Rollback success and cost measured | Mature for data | Mature for data | Not checked | Survey reports none of 435 works | **Open** |
| Consent and inheritance over a life record | Policy must be supplied | Policy must be supplied | Not found in this search | Not found in this search | **Open, needs ethics review** |

## Closest works
1. **Xu, Governed Persistent Memory**, arXiv:2608.12476, August 2026. Nearest to Paper 002. It defines no separate authority model and did not run SQL, event sourcing, Zep or Mem0 as baselines.
2. **Louck, origin-bound authority**, arXiv:2606.24322, June 2026. Nearest to Paper 003. It states that correlated corroborators can defeat its guarantee.
3. **Salas, Correct Is Not Governed**, arXiv:2608.12761, August 2026. Nearest to Papers 003 and 006 together. Its completeness contract failed to transfer (specificity 0.00 on 30 packets).
4. **Ding and others, Always-On Agents survey**, arXiv:2606.30306, June 2026. Six governance axes over 435 works.
5. **Dong and others, 2009**, source dependence. Nearest to the idea behind Paper 001.

## What can honestly be claimed
- A carefully hedged, public specification for long personal histories.
- An open comparison showing that plain SQL and event sourcing meet the specification. Xu did not run those baselines, so this negative result may be useful to others.
- A seeded, sealed test with an evidence-removed control. The parts are standard; no novelty is claimed.

## What should not be claimed
A new memory architecture, a new compression law, a new authority principle, or priority over the 2026 works. Internal dates from 2025 do not establish public priority.
