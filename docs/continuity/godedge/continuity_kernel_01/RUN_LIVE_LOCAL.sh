#!/bin/sh
# First-Wake local read-only UI. Requires Python 3 and an internet connection.
# Never silently falls back to a stale historical GitHub snapshot.
set -eu
cd "$(dirname "$0")"
mkdir -p state
python3 real_wake.py --db state/continuity.sqlite run --output state/reports
printf '\nVerified latest report. Local read-only UI: http://127.0.0.1:8791\n'
printf 'Press Ctrl+C to stop. The UI is accessible on this computer only.\n'
python3 real_wake.py --db state/continuity.sqlite serve --port 8791
