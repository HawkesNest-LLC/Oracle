# Errata and addendum: OF-GOV-003 (Publication 003)

Status: DRAFT, not approved, not canon. Date: 2026-12-16. Author and authority: Noah Alexander Hawkes. Drafted by: Claude (Anthropic) under Directive 007. The published v1.0 manuscript is unchanged.

Applies to blob `516b1778c68f5d2d43608ecb8c0e19374e982800`. Propositions 7.1 to 7.3 hold under their stated assumptions.

## C1. Weak comparator in section 10
The example contrasts the constitutional gate with a signature-only gate.

| Gate | Matches intended outcome | Wrongly permits |
|---|---:|---:|
| Signature only | 1/6 | 5 |
| Signature, scope and expiry | 4/6 | 2 |
| Ordinary policy engine: scope, expiry, revocation, fail closed | 6/6 | 0 |

Add the last two rows. The fixtures show that revocation matters. They show no advantage for SOV1. This agrees with the paper's own H5.

## C2. Missing references
- Confused deputy (section 12) is used without its source (Hardy, 1988, The Confused Deputy, Operating Systems Review 22(4), 36-38).
- CaMeL (Debenedetti and others, arXiv:2503.18813, 2025): provenance tracking and policy enforcement outside the model.
- Louck (arXiv:2606.24322, June 2026): authority bound to the origin of a memory item, with checked bounded models and attack tests.
- Salas, "Correct Is Not Governed" (arXiv:2608.12761, August 2026): separates correct outcomes from governed execution, with receipts and change provenance.
- Lampson (1974) is a reprint. Give the original: Fifth Princeton Symposium, March 1971, pp. 437-443.

## C3. Contribution statement (section 2)
Integrity, authority and receipts as separate properties now have direct 2026 prior work with experiments. Restate the contribution as a specification and test plan for long personal histories.
