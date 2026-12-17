#!/bin/sh
# Reproduce the Directive 007 benchmarks. Needs python3 (standard library) and node. No network.
set -e; cd "$(dirname "$0")"
cp of_exp_003_results.json /tmp/of003.expected.json
python3 of_exp_003.py > /dev/null
cmp of_exp_003_results.json /tmp/of003.expected.json && echo "OF-EXP-003 reproduced exactly"
python3 inv9_retrieval.py | tail -1
node ../blind/test.cjs | tail -1
# OF-EXP-002R: the archived script has a fixed output path, so run a path-patched copy and compare with the archived output.
T=$(mktemp -d); sed "s#/home/claude/audit/out/of_exp_002r.json#$T/r.json#" audit_001/code/of_exp_002r.py > "$T/x.py"; python3 "$T/x.py" > /dev/null
cmp "$T/r.json" audit_001/out/of_exp_002r.json && echo "OF-EXP-002R reproduced exactly"
