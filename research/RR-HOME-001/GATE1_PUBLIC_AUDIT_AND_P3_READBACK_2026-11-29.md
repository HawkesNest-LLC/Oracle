# RR-HOME-001 / RR-EXEC-001 / RR-PAPER-001 | Cross-Node Receipt and Publication Audit

**Inspection date:** 2026-11-29 America/Chicago (local tests recorded 2026-11-30 UTC)  
**Status:** Synthetic engineering evidence and existing AI-assisted working papers. Not preregistered human research; not new fictional canon.  
**Authority:** Noah.Physical. Publication of this public-safe, synthetic-only audit does not promote any experiment or manuscript to approved scientific truth.

## P1: RR-HOME-001 Gate 1 local evidence

A local sandbox inspection of `RR_HOME_001_Gate1_10Turn_AOE_Prototype.zip` showed 30 files. The ZIP structure passed `unzip -t`, and the included `SHA256SUMS.txt` passed `sha256sum -c` in the extracted directory.

- Archive SHA-256: `f24cacaff11b078bcdc4680fa392c2fafff5238e809a9475ed8eaface3200feb`
- Extracted Python sources: `engine.py`, `test_engine.py`, `ten_turns.py`, `demo.py`.
- Test evidence: `tests_raw.log` from the source package; fresh independent execution of `python -m unittest -v test_engine` within the extracted package ran 21 tests with 21 successful outcomes.
- Fresh stdout/stderr rerun log SHA-256: `af08e091dd3dcc1776c7ed9a2d8f385b9a8fe3ed7770194631c0a27acf515650`.
- The packaged `EXECUTION_RECEIPT.json`, `ten_turn_receipt.json`, and four synthetic world histories record ten actions per world and a clean-reset versus persistent-memory comparison.
- The ZIP archive is saved as a **private Google Drive file**, for authorized cross-node audit. This GitHub note is an index and receipt, **not** a public source-code mirror. Future independent auditors must obtain and verify the actual archive bytes; the current hash is not an external signature.
- No evidence of renderer parity (T5), blinded audit (T6), real NPC model dialogue or participant presence is claimed.

**Schema discrepancy:** The local engine uses 13 explicit event fields: `event_id`, `sequence_number`, `session_id`, `session_seed`, `actor_id`, `action`, `payload`, `causal_refs`, `witness_ids`, `previous_event_hash`, `resulting_state_hash`, `epistemic_class`, `event_hash`. Gemini's *handoff summary* referred to a nine-field schema plus `epistemic_class`. The complete Gemini specification was not directly inspected, and exact conformance remains **UNKNOWN**.

## P2: RR-HOME-001 protocol v0.2

The candidate protocol is published at [PROTOCOL_v0_2_CANDIDATE_2026-11-29.md](PROTOCOL_v0_2_CANDIDATE_2026-11-29.md). It includes:

- A conservative interpretation of the IPQ Spatial Presence measure, rather than unvalidated claims about 'living in a world'.
- Novelty-matched, polished between-session reset conditions B and D, with within-session memory.
- An explicit Day 15 attrition, missing-at-random analysis and sensitivity-analysis plan.

Current protocol source SHA-256: `9cab3f1dda7b72163921021cdaae91d02d20fe5b51350f15095e8113c4ca8ea1`.

**Status:** Candidate protocol, not formally preregistered; no human enrollment and no statistical effect reported.

## P3: Existing publications independently read back

### RR-EXEC-001

- File: [Execution Continuity](https://github.com/Noahhawkes/artificial-continuity/blob/main/research/RR-EXEC-001.md)
- Word count: 1,106 whitespace-delimited words.
- Git blob SHA-1: `5abc2f9da120472a7e85a5c0e13512d1f5d46cec`
- SHA-256 of retrieved UTF-8 file text: `b50de866a5a55d05c9b6cf8a8f6ddd74e74ca407dba8532d5a374b7806fd1692`
- Outcome: Existing working manuscript verified; no duplicate was created in `HawkesNest-LLC/Oracle`.

### RR-PAPER-001

- Package: [Witness-Grade Continuity](../papers/RR-PAPER-001/README.md)
- Manuscript: [MANUSCRIPT.md](../papers/RR-PAPER-001/MANUSCRIPT.md), 11,186 whitespace-delimited words **before bibliography** (11,320 inclusive).
- SHA-256 of manuscript UTF-8 text: `e49089621d200fd1ee1b6433b3df309ad54576c0cdbac4912c273806d1cc73ee`
- All seven package components read back, not just their file names.

| File | SHA-256 of retrieved UTF-8 text |
|---|---|
| MANUSCRIPT.md | `e49089621d200fd1ee1b6433b3df309ad54576c0cdbac4912c273806d1cc73ee` |
| README.md | `f1c922e777ca53ffcb8f147262fec3e10eba2be85c3ebc999d39b758f73122ea` |
| REFERENCES.bib | `494de7777fef9d2e3454e37e30a719b69db83c866e5544e4e96a5cbc3a51a3bc` |
| CLAIMS_AND_EVIDENCE.md | `9f1cb01ffac0c47d5c6fdac20cac1070e8e654e4a8ff4395ccdeb988422f0244` |
| REPRODUCIBILITY.md | `70bc314a0e8faf7bb16d4ce41e602f1c5cf1e934b0181365565af4941a8baab7` |
| LIMITATIONS.md | `046dcf1d892a783f4e7e78ca38a5177216f5dda6664b72d70f679d512fdd00e9` |
| CITATION.cff | `f82d3c3e741c5e20eaffca2da85d591ff5f394977b49639bc7bb82e156feffae` |

The retrieved working papers explicitly distinguish proposed experiments from conducted experiments. File existence and content hashes prove retrieval/integrity at the observed revision, not the truth of every claim. No peer review or general performance advantage is asserted.

## Next gate

1. Obtain Gemini's full v0.2 engineering specification; reconcile its schema before claiming implementation conformance.
2. Arrange authorized cross-node download/readback of the private Gate 1 package and verify archive hash.
3. Build actual presentation manipulations and test T5/T6 independently.
4. Keep human research, identity claims, and fictional canon separate. No automatic promotion.

**The witness must not become the author.**
