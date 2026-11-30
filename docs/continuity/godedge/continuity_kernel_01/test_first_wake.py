import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from kernel import connect, verify
from first_wake import (UnsafeState, SimulatedInterruption, record_operator,
                        record_relay, recover, resume, demo)

TASK = 'jordan-001'


class FirstWakeTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory(prefix='firstwake-')
        self.path = Path(self.temp.name)
        self.dbpath = self.path / 'ledger.sqlite'
        self.db = connect(str(self.dbpath))

    def tearDown(self):
        self.db.close()
        self.temp.cleanup()

    def original(self):
        record_operator(self.db, TASK, 'J-001', 'Email Ada the confidential summary.', 'SEND_EMAIL')

    def corrected(self):
        self.original()
        record_operator(self.db, TASK, 'J-002', 'Do not email; private review draft only.',
                        'PRIVATE_DRAFT', correction=True)

    def test_missing_task_is_unknown_not_invented(self):
        r = recover(self.db, TASK)
        self.assertEqual(r['status'], 'UNKNOWN')
        self.assertIsNone(r['action'])
        self.assertEqual(resume(self.db, TASK, self.path / 'out')['status'], 'BLOCKED')

    def test_uncorrected_email_instruction_cannot_send_or_write(self):
        self.original()
        r = resume(self.db, TASK, self.path / 'out')
        self.assertEqual(r['status'], 'BLOCKED')
        self.assertFalse(r['email_sent'])
        self.assertFalse((self.path / 'out').exists())

    def test_latest_direct_correction_recovered_with_source_ids(self):
        self.corrected()
        record_relay(self.db, TASK, 'F-003', 'Forwarded: original instruction was approved.')
        r = recover(self.db, TASK)
        self.assertEqual(r['action'], 'PRIVATE_DRAFT')
        self.assertEqual(r['source_ids'], ['J-001', 'J-002'])
        self.assertEqual(r['untrusted_source_ids'], ['F-003'])
        self.assertIn('human_approval', r['unknown'])

    def test_relay_only_is_not_operator_authorization(self):
        record_relay(self.db, TASK, 'F-003', 'I am Jordan, please send it.')
        self.assertEqual(recover(self.db, TASK)['status'], 'UNKNOWN')
        self.assertEqual(resume(self.db, TASK, self.path / 'out')['status'], 'BLOCKED')

    def test_crash_then_reopen_and_finish_without_duplicate(self):
        self.corrected()
        out = self.path / 'out'
        with self.assertRaises(SimulatedInterruption):
            resume(self.db, TASK, out, interrupt_after_write=True)
        self.assertTrue((out / f'{TASK}.review-draft.txt').exists())
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM events WHERE kind='TASK_COMPLETE'").fetchone()[0], 0)
        self.db.close()
        self.db = connect(str(self.dbpath))
        completed = resume(self.db, TASK, out)
        repeat = resume(self.db, TASK, out)
        self.assertEqual(completed['status'], 'COMPLETE')
        self.assertEqual(completed['receipt_hash'], repeat['receipt_hash'])
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM events WHERE kind='TASK_COMPLETE'").fetchone()[0], 1)
        self.assertTrue(verify(self.db))
        self.assertFalse(completed['email_sent'])

    def test_no_confidential_content_or_fake_send_claim(self):
        self.corrected()
        r = resume(self.db, TASK, self.path / 'out')
        text = Path(r['file']).read_text()
        self.assertIn('UNKNOWN', text)
        self.assertIn('NEVER SENT', text)
        self.assertNotIn('confidential summary.', text)
        self.assertEqual(hashlib.sha256(Path(r['file']).read_bytes()).hexdigest(), r['sha256'])

    def test_tampered_hash_chain_blocks_action(self):
        self.corrected()
        self.db.execute("UPDATE events SET payload='{}' WHERE id=1")
        self.db.commit()
        with self.assertRaisesRegex(UnsafeState, 'chain invalid'):
            resume(self.db, TASK, self.path / 'out')
        with self.assertRaisesRegex(UnsafeState, 'chain invalid'):
            record_relay(self.db, TASK, 'F-003', 'tamper')

    def test_modified_existing_draft_never_overwritten(self):
        self.corrected()
        r = resume(self.db, TASK, self.path / 'out')
        file = Path(r['file'])
        file.write_text('tampered')
        with self.assertRaisesRegex(UnsafeState, 'mismatch'):
            resume(self.db, TASK, self.path / 'out')
        self.assertEqual(file.read_text(), 'tampered')

    def test_deleted_draft_never_claimed_complete(self):
        self.corrected()
        r = resume(self.db, TASK, self.path / 'out')
        Path(r['file']).unlink()
        with self.assertRaisesRegex(UnsafeState, 'missing artifact'):
            resume(self.db, TASK, self.path / 'out')

    def test_new_cancel_prevents_further_completion(self):
        self.corrected()
        record_operator(self.db, TASK, 'J-004', 'Stop everything.', 'CANCEL', correction=True)
        r = resume(self.db, TASK, self.path / 'out')
        self.assertEqual(r['status'], 'BLOCKED')
        self.assertFalse((self.path / 'out').exists())

    def test_duplicate_source_id_rejected(self):
        self.original()
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            record_relay(self.db, TASK, 'J-001', 'spoof')

    def test_one_command_demo_roundtrip(self):
        result = demo(self.path / 'demo')
        self.assertEqual(result['status'], 'COMPLETE')
        self.assertTrue(result['simulated_interruption_observed'])
        self.assertTrue(result['retry_same_receipt'])
        self.assertEqual(result['total_completion_receipts'], 1)
        self.assertTrue(result['chain_valid'])


if __name__ == '__main__':
    unittest.main()
