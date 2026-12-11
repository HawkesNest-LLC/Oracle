"""Read-only migration check for ORACLE-style JSON ledgers (schema_version 1).

Usage: python3 check_migration.py path/to/ledger.json [...]

For each ledger, reports whether its chain verifies under the old ASCII rule,
whether it verifies under CJ-1, and which entries would need a new hash.
It never writes anything. An entry needs a new hash only if its payload
contains non-ASCII text.
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from canonical_json import canonical, legacy_ascii_canonical  # noqa: E402


def _entry_hash(prev, payload, canon):
    return hashlib.sha256((prev + "\n" + canon(payload)).encode("utf-8")).hexdigest()


def _verifies(entries, canon):
    prev = "GENESIS"
    for entry in entries:
        payload = {k: v for k, v in entry.items() if k not in ("prev_hash", "entry_hash")}
        if entry.get("prev_hash") != prev or entry.get("entry_hash") != _entry_hash(prev, payload, canon):
            return False
        prev = entry["entry_hash"]
    return True


def check(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    entries = data.get("entries", [])
    affected = [
        i for i, e in enumerate(entries)
        if legacy_ascii_canonical({k: v for k, v in e.items() if k not in ("prev_hash", "entry_hash")})
        != canonical({k: v for k, v in e.items() if k not in ("prev_hash", "entry_hash")})
    ]
    return {
        "ledger": str(path),
        "entries": len(entries),
        "verifies_old_ascii_rule": _verifies(entries, legacy_ascii_canonical),
        "verifies_cj1": _verifies(entries, canonical),
        "entries_needing_new_hash": affected,
    }


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(json.dumps(check(p), ensure_ascii=False))
