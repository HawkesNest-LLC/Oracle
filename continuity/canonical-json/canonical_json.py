"""One canonical JSON rule for every hash-chained ledger in this repository.

Rule (CJ-1):
  json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
  then encode as UTF-8 before hashing.

Why: before this rule, some ledgers escaped non-ASCII text (ensure_ascii=True)
and some did not, so the same record with an accented name ("café", "Zoë")
got two different hashes and the ledgers could not check each other.
ASCII-only records were never affected.

Not in this rule: Unicode normalization. "é" typed as one character (NFC)
and as "e" plus an accent mark (NFD) still hash differently. Whether to
normalize is a separate decision, because it changes what is hashed versus
what is stored.

Standard library only. Each ledger keeps its own copy of the one-line rule so
it stays loadable on its own; test_canonical_json.py checks they all agree.
"""
import hashlib
import json

RULE_ID = "CJ-1"


def canonical(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def digest(obj) -> str:
    return hashlib.sha256(canonical(obj).encode("utf-8")).hexdigest()


def legacy_ascii_canonical(obj) -> str:
    """The old rule some ledgers used. Kept only for migration checks."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
