# Errata: OF-RR-006 (Publication 006)

Status: DRAFT, not approved, not canon. Date: 2026-12-16. Author and authority: Noah Alexander Hawkes. Drafted by: Claude (Anthropic) under Directive 007. The published v1.0 manuscript is unchanged.

Applies to blob `ad1a393ae780c9143702c733a62cee00e8d0dd81`. The values .727, .997 and .927 in section 9 are correct.

## F1. Information bound (section 12)
Published: I(W;Y) <= I(W;X) <= I(W;E), assuming no other information about W enters downstream.
Problem: section 4 allows external knowledge in rendering, and a pretrained renderer always has some. A worked case gives I(W;Y) = .531 bits against I(W;E) = .119.
Replace with: I(W;Y) <= I(W;E,K), where K is everything the renderer knows beyond the evidence.
Consequence: accuracy alone does not show recovery. Add an evidence-removed condition to section 15.

## F2. Symbol conflict (section 9)
rho is the shared-error probability here (.2) and the pairwise correlation in the 001A results file (.583). Use q for the shock probability, as Paper 001 does.

## F3. Omitted negative results
The synthesis does not mention RR-CCS-003. Add: the adaptive policy lost to always-retrieve (mean cost 1.453 against 1.363, lower is better), and the strong Continuity Preservation Bound is not established.

## F4. Positioning (section 3)
Add the 2026 governed-memory literature listed in NOVELTY_REASSESSMENT.md. H12, the incremental value of the integrated architecture, is open. Current evidence favors the simpler conventional store for storage and query semantics.
