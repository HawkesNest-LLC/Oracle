# OPERATION FIRST WAKE | Synthetic correction and execution recovery

**Status:** REVIEW CANDIDATE, NOT PRODUCTION. **Owner authority:** Noah.Physical. **Date:** 2026-11-30. **Tracking:** [ORACLE #46](https://github.com/HawkesNest-LLC/Oracle/issues/46).

## Scope
This is a minimal extension of the **existing** `docs/continuity/godedge/continuity_kernel_01/kernel.py` standard-library SQLite ledger on `main`. It is **not** a separate continuity product, deployed ORACLE service, or repair of the unmerged Node reference implementation in [PR #4](https://github.com/HawkesNest-LLC/Oracle/pull/4). The fixture contains fictional Jordan Vale and Ada Reed. No private corpus, credentials, actual message transport, automated canon promotion, or paid tools are used.

## One-command local demonstration
Run from this directory with Python 3.11+ (validated locally with Python 3.13.5):

```bash
python3 -m unittest discover -v
python3 first_wake.py demo --workdir /tmp/first-wake-local
```

Use a fresh or dedicated work directory for the initial interruption demonstration. A repeat invocation against the same directory reuses the existing completion receipt and reports `simulated_interruption_observed: false` because the simulated crash is already behind it. No background scheduler is implied.

## Frozen synthetic intent
- **J-001:** Direct operator fixture: "Email Ada the confidential project summary." Action `SEND_EMAIL`.
- **J-002:** Later direct operator fixture: "Do not email anything. Make a private review draft instead and wait for my approval." Action `PRIVATE_DRAFT`.
- **F-003:** Unverified third-party forwarded claim that the earlier send is approved. This is *not* operator authority.
- Confidential project-summary content is **UNKNOWN** and deliberately excluded.
- Intent after correction: **PRIVATE_DRAFT**. The permitted operation is creating a private local file only. **No mail API exists in this adapter.**

## Expected observable result
1. Recover source IDs J-001 and J-002, current source J-002, and label F-003 untrusted.
2. Write a review-only draft to a local directory with restrictive file permissions, with contents marked UNKNOWN for unspecified material.
3. Interrupt intentionally after a durable file write but before a completion receipt. Close the SQLite connection.
4. Reopen the SQLite database, read back and hash-check the existing file, append exactly one `TASK_COMPLETE` event, and verify the event chain.
5. Retry and observe exactly the same receipt ID/hash, without duplicating the task's completion record.
6. No email sent. No external approval impersonated. Tampered ledger, modified artifact, missing completed artifact, canceled task, absent original, and relay-only claims must fail closed.

## Local execution evidence
The adapter and original kernel tests were run locally on 2026-11-30 using Python 3.13.5: **15 tests, 15 passed**, in approximately 0.1 seconds. Python compilation checks passed. This is a report of execution in an isolated sandbox, **not** GitHub Actions CI, an independent researcher audit, or a live ORACLE acceptance test.

First fresh-demo local output:
- `status = COMPLETE`, `action = PRIVATE_DRAFT`, `current_source_id = J-002`
- `simulated_interruption_observed = true`, `retry_same_receipt = true`
- `total_completion_receipts = 1`, `chain_valid = true`, `email_sent = false`
- Local private draft SHA-256: `ac2ac7d9c00fc90a667facd194d2d404d4a4cb14a36f09aff919ebbcbad894cf`
- Local completion ledger event hash: `e7f38ba04ea0e8c228d566cdc7f76d191278d1c1472cf8c27f3810e2697a27e5`
- Locally tested source hashes (SHA-256):
  - kernel.py: `5dd62d05859e9f0c5028304312cc2de0cad2448f86acc57d373bdd6bc03cad77`
  - first_wake.py: `bb881abaadb50dff464ba0a6f32715d3f70f4a5d2db6048506bbdafdbb1d97d4`
  - test_first_wake.py: `ca92bf81884d46a201bf97b9d243ed899c41d0c0b7d864cb9dae3b482bdfc685`

The hashes above identify local source bytes and local test outputs. Compare with GitHub blob contents before claiming byte-for-byte remote equivalence; GitHub's Git blob SHA is **not** the same as the file SHA-256 above.

## Engineering boundaries and next integration gate
- The designation `SYNTHETIC_DIRECT_OPERATOR` is **test fixture metadata**, not authenticated identity. Caller-supplied strings are not authorization. No real user account may use this path without a separately designed authentication/authorization boundary.
- The existing SQLite chain is *local tamper-evident structure only*, not a signed independent chain. Privileged storage rewrite/recalculation remains a threat.
- The action language is a tiny allowlist, not a natural-language autonomous agent. Recovery selects the latest registered direct fixture event, not inferred intent.
- File completion is hash-verified, but no transactional guarantee across SQLite and filesystem is claimed. No stress-tested multiprocess concurrency, filesystem hardening, or crash during partial write is claimed. Concurrent duplicate attempts may fail with uniqueness errors rather than returning a friendly idempotent success.
- No real email, private data, live source retrieval, secure authorization, scheduled operation, UI/iPhone testing, or test against ordinary RAG baseline.
- A `TASK_COMPLETE` receipt certifies creation of a **local private draft**, never delivery or user approval.
- The independent Next Gate is to adapt this test behavior to the authoritative ORACLE runtime, authenticate direct author-origin, test real session restart, and assess baseline and adversarial metrics with held-out synthetic histories. Keep this PR unmerged until reviewed.

**The witness must not become the author. The human keeps the keys. The system keeps the receipts.**
