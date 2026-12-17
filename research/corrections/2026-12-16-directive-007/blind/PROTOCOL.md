# OF-BLIND-001: blinded evaluation protocol v0.1

Status: DRAFT, not approved, not canon. Date: 2026-12-16. Author and authority: Noah Alexander Hawkes. Drafted by: Claude (Anthropic) under Directive 007. The published v1.0 manuscript is unchanged.

Purpose: score AI memory methods without any AI, document or connected drive holding the answer key. The working tool is the private page "Sealed memory test".

## How isolation works
| Risk seen in IB-EXP-001 | Control |
|---|---|
| Key stored where an AI could search | Key is computed in the owner's browser from a random 128-bit code and is not written to any document |
| Key author is also an AI | The generator is public code; the random code is made on the device and never sent to an AI |
| Questions changed after the fact | A SHA-256 fingerprint of the code, packets and key is fixed before testing |
| Leak goes unnoticed | A no-records packet should give zero correct codes; a hidden marker flags a copied key |
| Reuse after exposure | Opening a round ends it |
| Answers edited after scoring | Replies are fingerprinted and locked before opening |

## Steps
1. Write the analysis plan first: systems, number of rounds, margin, exclusions.
2. Start a round. Write the recovery code on paper. Send the fingerprint notice to REG or another witness.
3. For each system, open two new chats with memory, search and connected apps off. Paste one packet in each.
4. Lock every reply exactly as received, including failures.
5. Open and score. Save the full record.
6. Anyone can rebuild the round from the revealed code and compare fingerprints.

## Arms for question P2
Full records in context; conventional RAG; SQL store with model extraction; governed registry with the same extractor; no records. Match model, budget and information. The SQL arm is the main comparator.

## Analysis
- Primary: share of correct answers per invented item ("history"). Compare arms on the same histories, in pairs.
- Report each question type, each error type and the no-records result.
- Planning example: with a paired standard deviation of .25, detecting a .10 difference with 80% power needs about 49 histories, or 9 rounds. The .25 is an assumption; estimate it in a pilot and do not pool the pilot.
- Exclude a round only for a preset reason such as confirmed leakage, and report it.

## Verification done
Nine automated checks passed. A separate solver that reads only the packet text scored 36,000 of 36,000 over 1,500 rounds, so every question is answerable. A browser test covered sealing, locking, reload, opening, leak warnings and rebuilding. No AI system has been scored yet.

## Known limits
- "Nothing recorded" questions always have the same answer. A system that says NOT RECORDED to everything scores 27%. Read the code questions separately.
- The records are clean sentences. Version 0.2 needs messy conversation before it can fully answer P2.
- Isolation of each chat rests on the owner's setup and check box. The page cannot verify it.
- The fingerprint proves the round was not changed. It has no trusted timestamp unless a witness receives it before testing.
- Opening is irreversible only by convention: the owner could view the code early. The design protects against AI exposure, not against the owner.
- Claude wrote the generator. Another reviewer should inspect it.
