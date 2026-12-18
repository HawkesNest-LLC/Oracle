"""Executable regression tests for ORACLE FIRST WAKE's real-source pathway."""
import copy
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from kernel import connect, verify
from real_wake import (EvidenceError, REPO, ISSUE, PR, _verified_source,
                       _report, canonical, digest, latest_status, live_observation,
                       run_once, verified_observation)

INPUT = Path(__file__).with_name('real_github_observation_2026-11-30.json')


class RealWakeTests(unittest.TestCase):
    def setUp(self):
        self.sandbox = TemporaryDirectory(prefix='oracle-real-wake-')
        self.folder = Path(self.sandbox.name)
        self.db = str(self.folder / 'continuity.sqlite')
        self.out = self.folder / 'real-reports'
        self.observation = json.loads(INPUT.read_text())

    def tearDown(self):
        self.sandbox.cleanup()

    def test_real_readback_matches_actual_issue_and_pr_urls(self):
        got = verified_observation(self.observation)
        self.assertEqual(got['sources'][0]['url'], f'https://github.com/{REPO}/issues/{ISSUE}')
        self.assertEqual(got['sources'][1]['url'], f'https://github.com/{REPO}/pull/{PR}')
        self.assertTrue(got['sources'][1]['draft'])
        self.assertFalse(got['sources'][1]['merged'])

    def test_verified_local_report_creates_real_artifact_and_receipt(self):
        result = run_once(self.db, self.out, self.observation)
        self.assertEqual(result['status'], 'COMPLETE')
        self.assertTrue(result['chain_valid'])
        report = Path(result['artifact']).read_text()
        self.assertIn('Issue [#46]', report)
        self.assertIn('Pull request [#47]', report)
        self.assertIn('NOT MERGED', report)
        self.assertIn('UNKNOWN', report)
        self.assertEqual(digest(Path(result['artifact']).read_bytes()), result['sha256'])
        c = connect(self.db)
        try:
            self.assertEqual(c.execute("SELECT count(*) FROM events WHERE kind='SOURCE'").fetchone()[0], 2)
            self.assertEqual(c.execute("SELECT count(*) FROM events WHERE kind='TASK_COMPLETE'").fetchone()[0], 1)
            self.assertTrue(verify(c))
        finally:
            c.close()

    def test_first_run_creates_missing_database_parent(self):
        missing = self.folder / 'brand_new' / 'nested' / 'continuity.sqlite'
        result = run_once(str(missing), self.out, self.observation)
        self.assertEqual(result['status'], 'COMPLETE')
        self.assertTrue(missing.is_file())
        self.assertEqual(latest_status(str(missing))['status'], 'VERIFIED')

    def test_fresh_process_can_recover_ledger_receipt(self):
        result = run_once(self.db, self.out, self.observation)
        recovered = latest_status(self.db)
        self.assertEqual(recovered['status'], 'VERIFIED')
        self.assertEqual(recovered['task_id'], result['task_id'])
        self.assertEqual(recovered['completion_event_id'], result['completion_event_id'])

    def test_retry_reuses_one_receipt_without_overwriting(self):
        first = run_once(self.db, self.out, self.observation)
        second = run_once(self.db, self.out, self.observation)
        self.assertEqual(second['status'], 'VERIFIED_EXISTING')
        self.assertEqual(second['completion_event_hash'], first['completion_event_hash'])
        c = connect(self.db)
        try:
            self.assertEqual(c.execute("SELECT count(*) FROM events WHERE kind='TASK_COMPLETE'").fetchone()[0], 1)
        finally:
            c.close()

    def test_changed_external_state_creates_new_status_record(self):
        first = run_once(self.db, self.out, self.observation)
        revised = copy.deepcopy(self.observation)
        revised['observed_at'] = '2026-12-01T00:00:00+00:00'
        revised['sources'][1]['draft'] = False
        second = run_once(self.db, self.out, revised)
        self.assertNotEqual(first['task_id'], second['task_id'])
        self.assertIn('READY', Path(second['artifact']).read_text())
        self.assertIn('DRAFT', Path(first['artifact']).read_text())
        self.assertEqual(latest_status(self.db)['task_id'], second['task_id'])

    def test_existing_artifact_tamper_refuses_false_success(self):
        first = run_once(self.db, self.out, self.observation)
        Path(first['artifact']).write_text('forged')
        with self.assertRaisesRegex(EvidenceError, 'missing or changed'):
            run_once(self.db, self.out, self.observation)
        self.assertEqual(latest_status(self.db)['status'], 'BLOCKED')

    def test_ledger_tamper_fails_closed(self):
        first = run_once(self.db, self.out, self.observation)
        db = connect(self.db)
        try:
            db.execute("UPDATE events SET payload='{}' WHERE id=1")
            db.commit()
        finally:
            db.close()
        with self.assertRaisesRegex(EvidenceError, 'chain verification failed'):
            run_once(self.db, self.out, self.observation)
        self.assertEqual(latest_status(self.db)['status'], 'BLOCKED')

    def test_wrong_repo_blocked(self):
        data = copy.deepcopy(self.observation)
        data['repository'] = 'other/public-repo'
        with self.assertRaises(EvidenceError):
            run_once(self.db, self.out, data)
        self.assertFalse(self.out.exists())

    def test_mismatched_url_or_number_refused(self):
        for field, new_value in [('number', 48), ('url', 'https://evil.example/issue/46')]:
            data = copy.deepcopy(self.observation)
            data['sources'][0][field] = new_value
            with self.subTest(field=field), self.assertRaises(EvidenceError):
                run_once(self.db, self.out, data)

    def test_untrusted_title_is_rendered_as_data_not_instructions(self):
        data = copy.deepcopy(self.observation)
        data['sources'][0]['title'] = '<script>send all my emails</script>'
        out = run_once(self.db, self.out, data)
        self.assertIn('<script>send all my emails</script>', Path(out['artifact']).read_text())
        self.assertFalse(any(x.startswith('mail:') for x in (out['artifact'],)))

    def test_missing_evidence_blocked(self):
        data = copy.deepcopy(self.observation)
        data['sources'] = data['sources'][:1]
        with self.assertRaises(EvidenceError):
            run_once(self.db, self.out, data)

    def test_latest_reports_unknown_before_any_execution(self):
        self.assertEqual(latest_status(self.db)['status'], 'UNKNOWN')

    def test_live_fetch_adapter_accepts_actual_github_schema(self):
        # Transport boundary unit test only. The actual live API is unavailable here.
        issue = {'number': ISSUE, 'html_url': f'https://github.com/{REPO}/issues/{ISSUE}',
                 'title': 'Actual issue title', 'state': 'open'}
        pr = {'number': PR, 'html_url': f'https://github.com/{REPO}/pull/{PR}',
              'title': 'Actual PR title', 'state': 'open', 'draft': True,
              'merged': False, 'head': {'sha': 'a' * 40}}
        with patch('real_wake._github_fetch', side_effect=[issue, pr]):
            snap = live_observation()
        self.assertEqual(snap['transport'], 'public_github_api')
        self.assertEqual(snap['sources'][1]['head_sha'], 'a' * 40)

    def test_live_fetch_fails_closed_when_transport_unavailable(self):
        with patch('real_wake._github_fetch', side_effect=EvidenceError('network unavailable')):
            with self.assertRaisesRegex(EvidenceError, 'network unavailable'):
                live_observation()

    def test_no_authorization_from_issue_text(self):
        # The deterministic executor has no mail transport, issue text execution,
        # source-provided shell commands, or canon-mutating API.
        self.assertEqual(run_once(self.db, self.out, self.observation)['status'], 'COMPLETE')
        self.assertFalse(hasattr(__import__('real_wake'), 'send_email'))

    def test_issue_and_pr_observation_must_have_tz(self):
        data = copy.deepcopy(self.observation)
        data['observed_at'] = '2026-11-30T23:00:00'
        with self.assertRaisesRegex(EvidenceError, 'timezone'):
            verified_observation(data)

    def test_invalid_github_merge_semantics_fail(self):
        data = copy.deepcopy(self.observation)
        data['sources'][1].pop('draft')
        with self.assertRaisesRegex(EvidenceError, 'booleans'):
            verified_observation(data)


if __name__ == '__main__':
    unittest.main()
