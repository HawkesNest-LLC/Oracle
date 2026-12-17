# Errata and addendum: OF-MEM-002 (Publication 002)

Status: DRAFT, not approved, not canon. Date: 2026-12-16. Author and authority: Noah Alexander Hawkes. Drafted by: Claude (Anthropic) under Directive 007. The published v1.0 manuscript is unchanged.

Applies to blob `a81c807ca1e1218a64706e8937856bdc94498707`. The section 7 proposition is correct.

## B1. Close prior work was not cited (section 2)
"Governed Persistent Memory: Source-Bound State Semantics and Fail-Closed Release for Long-Horizon Agents" (Xu, arXiv:2608.12476, August 2026) predates this paper. It describes a bitemporal, append-only, source-bound memory with supersession, retraction, conflict isolation and fail-closed release, and it reports experiments. The titles are nearly the same.
Required: cite it, state the overlap, and consider a title change in any v1.1. No inference is made about how either work arose. Also cite Zep (arXiv:2501.13956) and the SQL:2011 temporal features (Kulkarni and Michels, SIGMOD Record 41(3), 2012).

## B2. Comparative result to add (section 12, H1 and H5)
OF-EXP-002R and OF-EXP-003 are exploratory, not preregistered, and use no language model.
- The governed registry, a bitemporal SQL store and an event-sourcing fold gave the same answer on all 15,000 queries over five seeds. The earlier run, without event sourcing, was 6,000 of 6,000.
- H1 is not supported against an equivalent store. H5, the predicted null, is consistent with the result.
- Removing corrections, recording time, approval, branch or conflict handling each lowers accuracy on at least one query type. The mechanisms matter. A special architecture to hold them was not needed.

## B3. The ten invariants (section 5)
A small SQLite schema enforces a working form of all ten. Each guard passed three checks: a legitimate action works, an attack is blocked, and the attack succeeds once the guard is removed. Invariant 9 is tested at retrieval, projection, past-state query and action time (inv9_retrieval.py, added in v2).
The invariants should be presented as a specification that ordinary databases can satisfy, not as evidence of a new mechanism.

## B4. OF-EXP-002 gives no support
See OF-EXP-002_STATUS.md.
