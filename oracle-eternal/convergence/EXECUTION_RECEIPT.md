# Convergence v0.1 execution receipt

- Date: 2026-12-16 (Central time).
- Source: HawkesNest-LLC/Oracle, pinned main commit 50e6542d9eafff4f0881958d9bdb9ff152d326f9.
- Test runtime: Python 3.12.16, cloud Linux, standard library.
- Upstream: 23/23 tests passed; candidate: 17/17 tests passed.
- Existing governance/ledger/queue were recovered unchanged. SHA-256:
  - policy.py ac6abf3e18d776255f54c16c53dfc5d28a0db809cb676e72cbe32196cdede120
  - ledger.py 205b496be49425f97d306c9fefad52044659eb59e0017e1f49d2d6308cb5092a
  - queue.py 6de16ec272dfe3fe0093db02d91385ba2945559721c14b2f92c0b7f374613c6c
- Actual local import: 8 upstream assignments (7 queued in pinned snapshot), 3 verified legacy ledger entries (reference hash/head, not copied into SQLite); five exact public README claims.
- Smoke exchange: same two source-bound claims generated as packets for Claude and ChatGPT/REG. REG copied the relevant public-safe fields manually into Claude's signed-in web chat, observed its JSON reply, transcribed it to JSON, and imported its candidate receipt. REG created the equivalent answer in this chat and imported its candidate receipt. Contexts matched. This is a real manual exchange, but not an authenticated automated adapter, blinded test, or independent confirmation of truth. The full serialized packet was not transmitted to Claude. Raw cloud session URL is private and not included in this public branch.
- Historical correction, restart, conflict, revocation, tamper test, stale response rejection, advisory-only candidate receipt and mock action refusal exercised by unit tests.
- Phases 4 and 5 were scaffolded and unit tested only, not activated. No independent evaluation, recursive gain, live computer control, full private archive migration, or laptop verification.
- Cost: no paid calls or new costs incurred. No production deployment, merges, or historical file modification. No sealed evaluator data accessed.
