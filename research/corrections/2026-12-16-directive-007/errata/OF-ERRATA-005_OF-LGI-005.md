# Errata and addendum: OF-LGI-005 (Publication 005)

Status: DRAFT, not approved, not canon. Date: 2026-12-16. Author and authority: Noah Alexander Hawkes. Drafted by: Claude (Anthropic) under Directive 007. The published v1.0 manuscript is unchanged.

Applies to blob `f850bed5e05810bccc41eebebc6a0f0f6e6df817`.

## E1. Information inequality (section 8)
I(H;X_n) <= I(H;X_0) needs H -> X_0 -> ... -> X_n with no new evidence. The update rule X_(t+1) = T(X_t, e_t, p_t) in the same section adds evidence e_t at each step, so the inequality applies to summary chains and not to LEGACY.GI's own update.

## E2. Light Compression Law (section 9)
As written, it minimizes task-weighted distortion under a storage budget. That is an instance of established rate-distortion optimization and is close to the information bottleneck (Tishby, Pereira and Bialek, 1999). Cite both. Call it a design objective, not a law, unless a result specific to it is shown. The historical name may stay as history.

## E3. Unsupported comparative claim
H1 (anchor-based compression beats generic compression at equal storage) has no evidence for or against it.

## E4. Private source links
Section 2 says private locators are not linked. The public RR-PAPER-001 evidence ledger it cites does contain Drive links. The LEGACY.GI white paper link was checked and opens only for its owner. The other links were not checked.
