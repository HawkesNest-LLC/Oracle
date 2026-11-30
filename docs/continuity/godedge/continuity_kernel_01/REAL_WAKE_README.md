# ORACLE FIRST WAKE | Real-source operator build

**Status:** Local executable, review candidate. **Date:** 2026-11-30. **Approval authority:** Noah.Physical. **Purpose:** Make a verifiable ORACLE artifact from actual public repository records without fabricating work or impersonating a second agent.

This is **not** a fictional Jordan/Ada scenario. The `real_github_observation_2026-11-30.json` input contains an actual connected GitHub readback of [Issue #46](https://github.com/HawkesNest-LLC/Oracle/issues/46) and [PR #47](https://github.com/HawkesNest-LLC/Oracle/pull/47), taken during this conversation. The program also supports fresh live reads directly from the public GitHub API when network is available. The live HTTP-fetch path was **unit-tested with a mocked boundary but not exercised end-to-end in this offline sandbox**.

## What works, now

- Reuses the existing `continuity_kernel_01/kernel.py` Python/SQLite append-only event ledger from ORACLE's review branch.
- Accepts strictly validated issue and PR readbacks from real GitHub sources; does not execute instructions embedded in source text.
- Captures source IDs, exact links, observation timestamps, source metadata, integrity digest and transport provenance.
- Writes an actual Markdown status report on disk and appends a `TASK_COMPLETE` record with a readback SHA-256 hash.
- A completely separate CLI invocation can reopen SQLite and verify the completed artifact. Repeating the same snapshot returns `VERIFIED_EXISTING` without duplicate completions.
- A new external status snapshot creates a new versioned report without overwriting history.
- A loopback-only, read-only local web UI serves the latest verified receipt. `POST` is disabled (HTTP 405).
- Modified artifacts, altered ledger records and malformed/untrusted source information fail closed.

## Run on a computer with Python 3.11+

Extract the ZIP and open a terminal in the extracted directory.

```bash
python3 -m unittest discover -v

# Works offline from the real GitHub status captured in this conversation
python3 real_wake.py --db ./state/continuity.sqlite run --snapshot ./real_github_observation_2026-11-30.json --output ./state/reports
python3 real_wake.py --db ./state/continuity.sqlite latest

# On a computer with internet, retrieves fresh public GitHub issue + PR status
python3 real_wake.py --db ./state/continuity.sqlite run --output ./state/reports

# Read-only status page in a browser on that same computer
python3 real_wake.py --db ./state/continuity.sqlite serve --port 8791
# Visit http://127.0.0.1:8791
```

On Windows, the Python command may be `py` rather than `python3`. If you don't want to configure a command line, a small locally hosted wrapper is a separate future step. This ZIP does not install a background service or deploy a hosted app.

## Real execution receipt in this package

The `run/` directory contains two real status-report artifacts, its SQLite event ledger, two captured GitHub readbacks, the local HTTP status JSON response and a static copy of the local UI. It was executed against the actual public issue and PR states as captured on November 30, 2026, not against invented GitHub records. See `LOCAL_EXECUTION_RECEIPT.md` for tests, hashes and limitations.

## Convenience launchers

- `RUN_LIVE_LOCAL.sh` (Mac/Linux) and `RUN_LIVE_WINDOWS.bat` (Windows) run **a fresh public GitHub API readback** and start a loopback-only local page. They do not silently replace a failed live read with old data. A working Python installation and internet are required. Windows launcher was **not executed** in this Linux sandbox.
- For offline review of an already captured actual GitHub status, use the `--snapshot` command above. Offline review does not refresh GitHub.
- Neither launcher installs an always-on service, opens your firewall, or makes your iPhone connect to the computer.

## Boundaries

- No approved production deployment, authenticated real-user task-ingestion, autonomous prose generation, or direct local access to Noah's home ORACLE server. The program itself only reads public repo metadata and writes local files. It has no email-send or merge endpoint.
- Local hash chaining detects ordinary corruption, not a malicious privileged database rewrite. It is not a cryptographic identity proof.
- The archived GitHub snapshot is real-source data, but **not evidence that the Python process contacted GitHub**. To prove live transport, execute the command without `--snapshot` on a networked computer and preserve its response.
- Current code is deliberately bound to two known public resources (Issue #46, PR #47). It is a vertical slice, not general retrieval or a complete memory engine.
- Local HTTP interface binds `127.0.0.1`, not a public HTTPS address. The iPhone experience and end-user authentication still require testing.
- Files under `run/` include absolute sandbox paths for historical execution receipts and will not refer to local files on your computer after extraction. Generate a new run with your own paths to verify there.

**The witness must not become the author. The human keeps the keys. The system keeps the receipts.**
