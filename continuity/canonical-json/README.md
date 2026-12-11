# Canonical JSON rule CJ-1 (DRAFT, for Noah.Physical review)

Status: PROPOSED on branch `claude/ledger-fixes-draft-zp3q4u`. Not merged.

## The rule

Every hash-chained ledger hashes a record as:

    json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)

encoded as UTF-8. Reference copy: `canonical_json.py`.

## Why (finding F3, Lost Engine report, 2026-12-07)

Two conventions were in use:

| Convention | Ledgers (this repo) |
|---|---|
| ensure_ascii=True (escapes accents) | oracle-eternal/engine/ledger.py, docs/continuity/godedge/continuity_kernel_01/kernel.py |
| ensure_ascii=False (keeps accents) | docs/continuity/operation-rendered-reality/candidate_ledger.py, mindcoin-branch-zero-v01/authorization_gate.py |

A record with an accented name got two different hashes, so the ledgers could
not check each other. Reproduced 2026-12-11: `{"text": "café — Ellie"}` hashed
`cfb18fa2…` under the first rule and `aff674d1…` under the second. Plain ASCII
records agreed. This branch moves the first two ledgers to the second rule.

## Migration

- Only entries whose payload contains non-ASCII text change hash.
- Checked 2026-12-11 on every branch of this repo: `oracle-eternal/ledger.json`
  (3 entries) and `eternal-alexandria/ledger.json` (1 entry) are all ASCII, so
  0 entries change. No migration is needed for committed data.
- `check_migration.py` is a read-only checker for any other ledger file
  (for example a local `oracle-eternal/state` copy). If it ever lists entries,
  the proposed migration is: write a new ledger with every entry rehashed in
  order under CJ-1, keep the old file untouched beside it, and add a ledger
  entry recording the old and new head hashes. Not written or run here.
- kernel_01 `continuity.db` files are not committed anywhere; any local copy
  should be run through the same check before use.

## Not covered

- Unicode normalization (NFC vs NFD). The same name typed two ways still hashes
  two ways under every ledger. Separate decision.
- Ledgers outside this repo: Executable-Files (reference kernel, validity gate)
  and oracle-ai-runtime `core/epistemic_ledger.py` (also escapes accents).

## Tests

    python3 -m unittest test_canonical_json

Loads each ledger by path and checks they all produce the same digest as the
reference rule, including accented and emoji text. Fails on the old code.
