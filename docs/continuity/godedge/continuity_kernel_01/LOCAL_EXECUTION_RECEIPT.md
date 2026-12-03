# ORACLE FIRST WAKE | Non-simulated local execution receipt

**As-of date:** 2026-11-30. **Computer:** isolated ChatGPT sandbox, Python 3.13.5, no direct network DNS access. **Source transport:** connected GitHub readback saved as a signed-off-by-this-session JSON snapshot, not an independent cryptographic signature.

- Real public source: ORACLE Issue #46, open at readback.
- Real public source: ORACLE PR #47, open, draft, not merged, head `29dcc637c26120c50d9a4955a30ffdd0728031eb` at readback.
- No fabricated external GitHub task, no send operation, no repository merge, no simulated person or story actor.

## Commands executed

```text
python3 -m unittest discover -v
21 tests ran, 21 passed (0.110s)

python3 real_wake.py --db /mnt/data/oracle_real_wake/run/continuity.sqlite run --snapshot real_github_observation_2026-11-30.json --output /mnt/data/oracle_real_wake/run/reports
status: COMPLETE
completion_event_id: 3
chain_valid: true

python3 real_wake.py --db /mnt/data/oracle_real_wake/run/continuity.sqlite latest
status: VERIFIED

python3 real_wake.py --db /mnt/data/oracle_real_wake/run/continuity.sqlite run --snapshot real_github_observation_2026-11-30.json --output /mnt/data/oracle_real_wake/run/reports
status: VERIFIED_EXISTING; completion_event_id: 3

HTTP GET http://127.0.0.1:8791/api/status -> 200 and JSON receipt
HTTP GET http://127.0.0.1:8791/ -> 200 and HTML status page
HTTP POST http://127.0.0.1:8791/api/status -> 405 (write refused)
```

## Actual artifact hashes

- Actual report SHA-256: `97696bf960e9bcd08065ca2a2379c1a32d81c7ec6e7d7202dc74e7737acb6595`
- Actual GitHub observation SHA-256 after canonical normalized serialization: `5d47c62161051755f340702bc169a51ab6a7b63bc5d5cc03ca4abb5cad15992f`
- SQLite completion event hash: `7cc2d337202b4511d75deb84ef47b651553e25efd1df39b4be65850b9f4fc084`
- Local database source events: 2.
- Local database completion events: 1.
- Source/snapshot metadata are historical 2026-11-30 readbacks; rerun live from network to refresh current state.

## Evidentiary limits

A subsequent validation additionally confirmed a fresh run creates its nested SQLite database directory without manual preparation. The status receipt verifies the local artifact and the internal SQLite chain. It does not prove the author identity of issue contents, prove GitHub's content against a signed transparency log, establish LLM memory quality, show that the actual ORACLE server is functioning, or show iPhone acceptance. Synthetic unit fixtures are used for failure-mode tests; the **observed production-source report itself uses real GitHub records**.
