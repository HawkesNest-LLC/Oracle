"""Conformance tests for the shared canonical JSON rule (CJ-1).

Loads each ledger module by file path (they are standalone scripts, not a
package) and checks that every one hashes the same record the same way.
Standard library only: python3 -m unittest test_canonical_json
"""
import hashlib
import importlib.util
import json
import sys
import unicodedata
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(HERE))
import canonical_json as cj  # noqa: E402
import check_migration  # noqa: E402


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, REPO / rel)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ORACLE_LEDGER = _load("cj_oracle_ledger", "oracle-eternal/engine/ledger.py")
KERNEL_01 = _load("cj_kernel_01", "docs/continuity/godedge/continuity_kernel_01/kernel.py")
CANDIDATE = _load("cj_candidate", "docs/continuity/operation-rendered-reality/candidate_ledger.py")
GATE = _load("cj_gate", "docs/rendered-reality/research/mindcoin-branch-zero-v01/authorization_gate.py")

# Each ledger's own "hash this payload" path, reduced to sha256(canonical(payload)).
HASHERS = {
    "oracle-eternal ledger.py": lambda p: hashlib.sha256(ORACLE_LEDGER.canonical(p).encode("utf-8")).hexdigest(),
    "continuity_kernel_01": KERNEL_01.digest,
    "candidate_ledger": CANDIDATE.digest,
    "authorization_gate": GATE.sha256,
}

# Pinned digests. If one of these changes, every stored hash changes with it.
GOLDEN = [
    ({"text": "cafe - Ellie"}, "08a1efdf0fbd0a43ba63042377e838cb478dd4ace2dd42329edd5561938c5154"),
    ({"text": "café — Ellie"}, "aff674d1583d8b69de44bc1dabdc39a5f9fd334bbb6152ec595dcc6d0c0ee0ea"),
]


class CanonicalJsonTests(unittest.TestCase):
    def test_reference_rule_matches_pinned_digests(self):
        for payload, expected in GOLDEN:
            self.assertEqual(cj.digest(payload), expected, payload)

    def test_old_rule_split_accented_names(self):
        # The F3 bug, kept as a record: the two old conventions disagree on
        # accented text and agree on plain ASCII.
        accented = {"text": "café — Ellie"}
        ascii_only = {"text": "cafe - Ellie"}
        self.assertNotEqual(cj.legacy_ascii_canonical(accented), cj.canonical(accented))
        self.assertEqual(cj.legacy_ascii_canonical(ascii_only), cj.canonical(ascii_only))

    def test_every_ledger_agrees_with_the_rule(self):
        payloads = [p for p, _ in GOLDEN] + [
            {"name": "Zoë Example", "note": "naïve \U0001F680", "n": [1, 2, {"b": "ü", "a": None}]},
            {"z": 1, "a": {"y": "日本", "x": [True, False]}},
        ]
        for payload in payloads:
            want = cj.digest(payload)
            for name, hasher in HASHERS.items():
                self.assertEqual(hasher(payload), want, "%s disagrees on %r" % (name, payload))

    def test_kernel_01_chain_verifies_with_accented_payload(self):
        import sqlite3
        conn = sqlite3.connect(":memory:")
        conn.execute("CREATE TABLE events(id INTEGER PRIMARY KEY, ts TEXT, kind TEXT, claim_id TEXT, payload TEXT, prev_hash TEXT, event_hash TEXT)")
        KERNEL_01.append(conn, "CLAIM", "S01", {"text": "Zoë said café", "attribution": "synthetic"})
        self.assertTrue(KERNEL_01.verify(conn))

    def test_oracle_ledger_chain_verifies_with_accented_payload(self):
        payload = {"kind": "note", "text": "Zoë said café"}
        h = ORACLE_LEDGER.entry_hash(ORACLE_LEDGER.GENESIS_PREV, payload)
        ledger = {"schema_version": 1, "entries": [dict(payload, prev_hash=ORACLE_LEDGER.GENESIS_PREV, entry_hash=h)]}
        self.assertEqual(ORACLE_LEDGER.verify_chain(ledger), (True, -1))

    def test_unicode_normalization_is_not_part_of_cj1(self):
        # Documented gap, not a fix: NFC and NFD forms of one name still differ.
        nfc = {"text": unicodedata.normalize("NFC", "café")}
        nfd = {"text": unicodedata.normalize("NFD", "café")}
        self.assertNotEqual(cj.digest(nfc), cj.digest(nfd))

    def test_committed_ledgers_need_no_migration(self):
        for rel in ("oracle-eternal/ledger.json", "eternal-alexandria/ledger.json"):
            result = check_migration.check(REPO / rel)
            self.assertTrue(result["verifies_old_ascii_rule"], rel)
            self.assertTrue(result["verifies_cj1"], rel)
            self.assertEqual(result["entries_needing_new_hash"], [], rel)
            ok, bad = ORACLE_LEDGER.verify_chain(json.loads((REPO / rel).read_text(encoding="utf-8")))
            self.assertTrue(ok, "%s first bad entry %d" % (rel, bad))


if __name__ == "__main__":
    unittest.main()
