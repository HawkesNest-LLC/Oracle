# Operation Convergence v0.1.1 (review candidate)

Local, zero-cost continuity pilot on ORACLE Eternal First Light at commit
`50e6542d9eafff4f0881958d9bdb9ff152d326f9`. No existing files modified.
Python 3.10+, standard library only. No internet, APIs, model loading, or installation.

## Launch
Windows: open `launch.cmd` (requires Python Launcher); macOS/Linux: `sh launch.sh`.
The launch script imports the pinned assignment queue and five exact excerpts of
the First Light documentation into a local SQLite database outside the repository,
then lists tasks. No existing ORACLE database is overwritten. To use a custom state:

```sh
python oracle.py --db ./local.db init
python oracle.py --db ./local.db seed
python oracle.py --db ./local.db tasks
python oracle.py --db ./local.db query runtime.model_path
python oracle.py --db ./local.db packet claude "What did the pinned README say?" runtime.model_path
```

Save the packet JSON to a file (redirect stdout). Manually inspect it before pasting
only the packet into a model chat. Ask for a JSON answer with integer claim IDs, e.g.
`{"answer":"The document stated ...","claims":[13]}`. Save the actual reply
verbatim as JSON. Use `python oracle.py --db ./local.db response packet.json reply.json`.
Responses are candidate receipts, not facts. The adapter name is caller-selected,
not authenticated, and free-text entailment is not verified. No APIs or automatic
chat access; a local model may be used manually but none is installed/configured here.

To record a human-reviewed exact source excerpt:
```sh
python oracle.py --db ./local.db claim sample.color blue synthetic:demo source.txt
python oracle.py --db ./local.db query sample.color
```
The source file must contain the exact excerpt "blue". Default visibility is local-only.
Use `--public-safe` only after manually reviewing all fields. Use `--replaces CLAIM_ID`
to correct an active claim, `--as-of SEQ` to query its historical state, and
`revoke SOURCE_ID` to suppress a source in current and historical results.
Revocation does not erase stored bytes or recalls from earlier exports. No full
historical data import is done. No semantic extraction or identity equivalence is proven.

## Research gates
- Phase 1: upstream queue, ledger hash verification and public documentation excerpts.
  Real private memory, identity and conversation archives not recovered or imported.
- Phase 2: manual adapter packet/response interchange. No automatic authenticated
  model calls. Dry-run tests are synthetic rather than live model results.
- Phase 3: exact key retrieval, conflict/unknown detection, correction, as-of and
  revocation. Tasks are the pinned snapshot; no external progress reconciliation.
- Phase 4: bounded proposal-only receipt scaffolding (max 10), no code modification,
  candidate application, claimed improvement or hidden holdout run.
  Independent evaluator and preregistered strong conventional baselines required.
- Phase 5: mock inspect of named logical targets, simulated receipt only; no actual
  OS operations. Denies arbitrary targets/writes. Live control requires separate authorization.

## Trust boundary
Existing policy, ledger and queue modules are imported unchanged. The original
configuration pause and zero-dollar settings gate writes and queries.
The local operator and filesystem are trusted. SQLite triggers and a hash chain detect
ordinary edits but cannot protect against a privileged local user who rewrites the
database and recomputes hashes. No authentication, cryptographic signatures,
OS sandbox, encryption, secure deletion, or independently anchored head is provided.
Credential-pattern scanning is not general PII detection; public-safe tagging and
question wording require operator review. Never place actual private state in Git.
No task/authority change is inferred from model text. No production deployment.

## Tests
From checkout root:
```sh
python -m unittest discover -s oracle-eternal/tests -v
python -m unittest discover -s oracle-eternal/convergence -p 'test_*.py' -v
```
Independent verification is pending. See `EXECUTION_RECEIPT.md`.

Revision 0.1.1: matching source references and exact content hashes are suppressed
together on revocation; known local-only aliases also suppress transport. This
is conservative and cannot recognize paraphrased or transformed copies.
See REVISION_0.1.1.md.
