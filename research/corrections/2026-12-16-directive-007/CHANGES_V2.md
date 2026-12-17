# Changes from v1 to v2 (2026-12-16)
- References: the eight open or partly open entries were checked. Hardy 1988 was checked.
- Invariant 9 was extended from action time to retrieval, projection and past-state queries.
- RSI-001 review results N-15 to N-17 were added to the register.
- No v1 finding was reversed. The v1 package is kept unchanged.

## Weaknesses found in Claude's own benchmark
- OF-EXP-002R and OF-EXP-003 give every method clean structured events, including the exact record a correction refers to. They skip the hard step, turning language into records. They cannot show which method works better with a real model.
- One author wrote the generator, the truth function and all methods. Agreement on 15,000 queries shows equal semantics, not independent confirmation.
- The five seeds vary the data only. They do not widen the kinds of event tested.
