# Errata: OF-IDR-004 (Publication 004)

Status: DRAFT, not approved, not canon. Date: 2026-12-16. Author and authority: Noah Alexander Hawkes. Drafted by: Claude (Anthropic) under Directive 007. The published v1.0 manuscript is unchanged.

Applies to blob `9d459ef89bfcc6b1248748b760c81e395406195b`. Checked and correct: the (1+TV)/2 result and the unrolled error bound.

## D1. Migration condition (section 4)
Published condition: phi_B(T_B(M(x),u)) = phi_A(T_A(x,u)) for all x and u.
Problem: it constrains B only at freshly imported states M(x). A three-state example meets it for every x, yet A runs 0,1,2,2 and B runs 0,1,0,1. The text's closure clause excludes this case, so the claim is not false, but that clause carries the proof and the protocol never tests it.
Replace with: for every pair (x,z) with phi_A(x) = phi_B(z) and every u, phi_A(T_A(x,u)) = phi_B(T_B(z,u)); and phi_B(M(x)) = phi_A(x). Equality of abstract trajectories follows by induction. This is a standard simulation relation.
Protocol change: add multi-step tests after import. One-step probes are not enough.

## D2. Type of M
M is defined as a map to a distribution and then used as a point map. State that the deterministic condition assumes a deterministic M.

## D3. Information bound (section 7)
H -> E -> C bounds the checkpoint, and that is correct. It does not bound the output of a pretrained model that reads the checkpoint. If K is the model's prior knowledge: I(H;Y) <= I(H;C,K).
Protocol change: add a condition with the evidence removed, so recovery can be told apart from informed guessing.

## D4. References
Schlegel (2024) and LongMemEval are listed but not discussed in the body.
