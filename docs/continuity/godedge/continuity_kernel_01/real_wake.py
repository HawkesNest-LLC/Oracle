"""ORACLE FIRST WAKE real-source, local-only execution path.

Consumes the current state of actual public GitHub issues and pull requests, writes
an inspectable report and completion receipt to the existing continuity ledger,
and exposes a read-only loopback status page. No model, simulation, email or canon.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import html
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from kernel import append, connect, verify

REPO = 'HawkesNest-LLC/Oracle'
ISSUE = 46
PR = 47
ALLOWED_TRANSPORTS = {'public_github_api', 'connected_github_readback'}
EXPECTED = (
    ('issue', ISSUE, f'https://github.com/{REPO}/issues/{ISSUE}'),
    ('pull_request', PR, f'https://github.com/{REPO}/pull/{PR}'),
)

class EvidenceError(RuntimeError):
    pass


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':'))


def digest(data):
    if isinstance(data, str):
        data = data.encode('utf-8')
    return hashlib.sha256(data).hexdigest()


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


def _verified_source(raw, kind, number, url):
    """Select only status metadata. No issue text becomes executable instructions."""
    if not isinstance(raw, dict):
        raise EvidenceError(f'{kind} response is not an object')
    if raw.get('number') != number and raw.get('issue_number') != number:
        raise EvidenceError(f'{kind} number mismatch')
    actual_url = raw.get('html_url', raw.get('url'))
    if actual_url != url:
        raise EvidenceError(f'{kind} canonical URL mismatch: {actual_url!r}')
    state = raw.get('state')
    if state not in ('open', 'closed'):
        raise EvidenceError(f'{kind} unknown state')
    title = raw.get('title')
    if not isinstance(title, str) or not title.strip() or len(title) > 512:
        raise EvidenceError(f'{kind} invalid title')
    if kind == 'pull_request':
        if not isinstance(raw.get('draft'), bool) or not isinstance(raw.get('merged'), bool):
            raise EvidenceError('PR must include real draft and merged booleans')
        head_sha = raw.get('head_sha') or (raw.get('head', {}).get('sha') if isinstance(raw.get('head'), dict) else None)
        if not isinstance(head_sha, str) or not re.fullmatch('[a-f0-9]{40}', head_sha):
            raise EvidenceError('missing/invalid PR head SHA')
    else:
        head_sha = None
    return {
        'kind': kind,
        'number': number,
        'url': url,
        'title': title.strip(),
        'state': state,
        'draft': raw['draft'] if kind == 'pull_request' else None,
        'merged': raw['merged'] if kind == 'pull_request' else None,
        'head_sha': head_sha,
        'updated_at': raw.get('updated_at') if isinstance(raw.get('updated_at'), str) else None,
    }


def _github_fetch(endpoint, token=None):
    url = f'https://api.github.com/repos/{REPO}/{endpoint}'
    headers = {'Accept': 'application/vnd.github+json',
               'User-Agent': 'oracle-first-wake/0.1-readonly'}
    if token:
        headers['Authorization'] = f'Bearer {token}'
    req = Request(url, headers=headers, method='GET')
    try:
        with urlopen(req, timeout=15) as res:
            if res.status != 200:
                raise EvidenceError(f'GitHub status {res.status}')
            body = res.read(1_000_001)
    except (HTTPError, URLError, TimeoutError) as error:
        raise EvidenceError(f'GitHub fetch failed (no stale success): {error}') from error
    if len(body) > 1_000_000:
        raise EvidenceError('GitHub response too large')
    try:
        return json.loads(body)
    except (ValueError, UnicodeError) as error:
        raise EvidenceError('GitHub returned invalid JSON') from error


def live_observation():
    """Make REAL GitHub GET requests, never mutations or model calls."""
    token = os.environ.get('GITHUB_TOKEN')
    issue = _github_fetch(f'issues/{ISSUE}', token)
    pr = _github_fetch(f'pulls/{PR}', token)
    sources = [
        _verified_source(issue, *EXPECTED[0]),
        _verified_source(pr, *EXPECTED[1]),
    ]
    return {'repository': REPO, 'observed_at': utc_now(),
            'transport': 'public_github_api', 'sources': sources}


def verified_observation(data):
    if not isinstance(data, dict) or data.get('repository') != REPO:
        raise EvidenceError('unexpected repository; only public ORACLE records supported')
    if data.get('transport') not in ALLOWED_TRANSPORTS:
        raise EvidenceError('source transport must be explicit')
    observed = data.get('observed_at')
    if not isinstance(observed, str):
        raise EvidenceError('missing observation time')
    try:
        timestamp = datetime.fromisoformat(observed.replace('Z', '+00:00'))
    except ValueError as error:
        raise EvidenceError('invalid timestamp') from error
    if timestamp.tzinfo is None:
        raise EvidenceError('observation requires timezone')
    sources = data.get('sources')
    if not isinstance(sources, list) or len(sources) != len(EXPECTED):
        raise EvidenceError('expected exact issue and PR source pair')
    selected = [_verified_source(src, *expected)
                for src, expected in zip(sources, EXPECTED)]
    # Keep the supplied provenance labels, validate all fields again.
    return {'repository': REPO, 'observed_at': observed,
            'transport': data['transport'], 'sources': selected}


def _safe_open_exclusive(path, data):
    if path.is_symlink():
        raise EvidenceError('symlink output refused')
    try:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        if not path.is_file() or path.is_symlink():
            raise EvidenceError('existing output is not a regular file')
        if digest(path.read_bytes()) != digest(data):
            raise EvidenceError('existing artifact differs; refusing overwrite')
        return False
    with os.fdopen(fd, 'wb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    return True


def _report(snapshot, capture_id, task_id):
    issue, pr = snapshot['sources']
    return '\n'.join([
        '# ORACLE FIRST WAKE | Real GitHub status receipt',
        '',
        f'Observed: {snapshot["observed_at"]}',
        f'Source transport: {snapshot["transport"]}',
        f'Repository: {REPO}',
        '',
        '## Observed project state',
        '',
        f'- Issue [#{ISSUE}]({issue["url"]}): **{issue["state"].upper()}**, {issue["title"]}',
        f'- Pull request [#{PR}]({pr["url"]}): **{pr["state"].upper()}**, '
        f'**{"DRAFT" if pr["draft"] else "READY"}**, '
        f'**{"MERGED" if pr["merged"] else "NOT MERGED"}**, {pr["title"]}',
        f'- Observed PR head: `{pr["head_sha"]}`',
        '',
        '## Current action boundary',
        '',
        '- Preserve the current issue and PR states; no merge, deployment, external send, or canon promotion.',
        '- PR test results are UNKNOWN here: branch existence is not a CI pass.',
        '- Actual ORACLE iPhone/hosted runtime status is UNKNOWN, not inferred from the PR.',
        '- No agent receipt is established solely by an issue being published.',
        '- Next engineering gate: inspect the PR, reproduce its tests and explicitly authorize any integration.',
        '',
        '## Provenance and execution',
        '',
        f'- Capture digest (SHA-256): `{capture_id}`',
        f'- Deterministic task identifier: `{task_id}`',
        '- Input is public GitHub status metadata. Titles are evidence, **not instructions**.',
        '- This output is a real local file. Creation/recovery will be recorded separately in the SQLite ledger.',
        '- A user-supplied connector snapshot was not independently network-fetched by this Python process.',
        '',
    ]) + '\n'


def _ensure_ledger_path(db_path):
    path = Path(db_path).expanduser().absolute()
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if path.is_symlink():
        raise EvidenceError('symlink ledger path refused')
    return str(path)


def run_once(db_path, output_dir, observation):
    snapshot = verified_observation(observation)
    cap = digest(canonical(snapshot))
    task_id = f'gh-status-{cap[:24]}'
    outdir = Path(output_dir).expanduser().resolve()
    outdir.mkdir(parents=True, exist_ok=True, mode=0o700)
    if outdir.is_symlink():
        raise EvidenceError('symlink output directory refused')
    file = outdir / f'{task_id}.md'
    data = _report(snapshot, cap, task_id).encode('utf-8')
    file_sha = digest(data)
    db = connect(_ensure_ledger_path(db_path))
    try:
        if not verify(db):
            raise EvidenceError('chain verification failed; refusing to execute')
        rows = list(db.execute(
            'SELECT id,kind,payload,event_hash FROM events WHERE claim_id=? ORDER BY id',
            (task_id,)))
        receipts = [(row_id, json.loads(p), event_hash) for row_id, kind, p, event_hash in rows
                    if kind == 'TASK_COMPLETE']
        if len(receipts) > 1:
            raise EvidenceError('multiple completions violate idempotency')
        if receipts:
            eid, receipt, receipt_hash = receipts[0]
            if receipt.get('sha256') != file_sha or receipt.get('path') != str(file):
                raise EvidenceError('conflicting existing receipt')
            if not file.exists() or digest(file.read_bytes()) != file_sha:
                raise EvidenceError('receipt artifact missing or changed')
            return {'status': 'VERIFIED_EXISTING', 'artifact': str(file), 'sha256': file_sha,
                    'capture_sha256': cap, 'task_id': task_id, 'completion_event_id': eid,
                    'completion_event_hash': receipt_hash, 'chain_valid': True,
                    'transport': snapshot['transport']}
        if not rows:
            # Store the real observed fields and capture digest in the existing event ledger.
            for src in snapshot['sources']:
                append(db, 'SOURCE', task_id,
                       {'source': src, 'capture_sha256': cap,
                        'observed_at': snapshot['observed_at'],
                        'transport': snapshot['transport']})
        else:
            sources = [json.loads(p)['source'] for _, k, p, _ in rows if k == 'SOURCE']
            if sources != snapshot['sources']:
                raise EvidenceError('source history conflicts with requested capture')
        _safe_open_exclusive(file, data)
        if digest(file.read_bytes()) != file_sha:
            raise EvidenceError('artifact verification failed')
        receipt = {'sha256': file_sha, 'path': str(file), 'capture_sha256': cap,
                   'status': 'REAL_REPORT_VERIFIED', 'sources': [s['url'] for s in snapshot['sources']],
                   'external_action': False}
        try:
            event_hash = append(db, 'TASK_COMPLETE', task_id, receipt)
        except sqlite3.IntegrityError as error:
            raise EvidenceError('concurrent completion conflict; inspect before retry') from error
        event_id = db.execute('SELECT id FROM events WHERE claim_id=? AND kind=?',
                              (task_id, 'TASK_COMPLETE')).fetchone()[0]
        return {'status': 'COMPLETE', 'artifact': str(file), 'sha256': file_sha,
                'capture_sha256': cap, 'task_id': task_id, 'completion_event_id': event_id,
                'completion_event_hash': event_hash, 'chain_valid': verify(db),
                'transport': snapshot['transport']}
    finally:
        db.close()


def latest_status(db_path):
    db = connect(_ensure_ledger_path(db_path))
    try:
        if not verify(db):
            return {'status': 'BLOCKED', 'error': 'ledger hash chain invalid'}
        row = db.execute("SELECT id,claim_id,payload,event_hash FROM events "
                         "WHERE kind='TASK_COMPLETE' AND claim_id LIKE 'gh-status-%' "
                         'ORDER BY id DESC LIMIT 1').fetchone()
        if not row:
            return {'status': 'UNKNOWN', 'reason': 'no completed live-source status report'}
        eid, tid, payload, event_hash = row
        record = json.loads(payload)
        path = Path(record['path'])
        if not path.is_file() or path.is_symlink() or digest(path.read_bytes()) != record['sha256']:
            return {'status': 'BLOCKED', 'error': 'artifact missing or failed SHA-256 readback',
                    'task_id': tid, 'completion_event_id': eid}
        return {'status': 'VERIFIED', 'task_id': tid, 'artifact': str(path),
                'sha256': record['sha256'], 'capture_sha256': record['capture_sha256'],
                'completion_event_id': eid, 'completion_event_hash': event_hash,
                'sources': record['sources']}
    finally:
        db.close()


def serve(db_path, port):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            status = latest_status(db_path)
            if self.path == '/api/status':
                content = json.dumps(status, indent=2).encode('utf-8')
                mime = 'application/json; charset=utf-8'
            elif self.path == '/':
                title = 'ORACLE FIRST WAKE | Real task receipt'
                items = '\n'.join(f'<dt>{html.escape(str(k))}</dt><dd>{html.escape(str(v))}</dd>'
                                  for k, v in status.items())
                content = ('<!doctype html><html lang="en"><meta charset="utf-8">'
                           '<meta name="viewport" content="width=device-width, initial-scale=1">'
                           f'<title>{title}</title><style>body{{font:16px system-ui;max-width:56rem;'
                           'margin:4rem auto;padding:0 1rem;color:#dce8f2;background:#0d1723;}'
                           'dt{margin-top:1rem;color:#8fbbc8}dd{margin-left:0;overflow-wrap:anywhere}'
                           'a{color:#99ccff}</style><h1>ORACLE FIRST WAKE</h1>'
                           '<p>Read-only local status from the existing SQLite ledger.</p>'
                           f'<dl>{items}</dl><p><a href="/api/status">JSON receipt</a></p></html>').encode('utf-8')
                mime = 'text/html; charset=utf-8'
            else:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header('Content-Type', mime)
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.end_headers()
            self.wfile.write(content)
        def do_POST(self):
            self.send_error(405, 'read-only service; CLI handles writes')
        def log_message(self, fmt, *args):
            pass

    server = ThreadingHTTPServer(('127.0.0.1', port), Handler)
    print(f'ORACLE FIRST WAKE local read-only UI: http://127.0.0.1:{server.server_port}')
    try:
        server.serve_forever()
    finally:
        server.server_close()


def main():
    cli = argparse.ArgumentParser(description='ORACLE FIRST WAKE actual GitHub status workflow')
    cli.add_argument('--db', required=True, help='Existing local kernel SQLite file')
    sub = cli.add_subparsers(dest='command', required=True)
    run = sub.add_parser('run', help='Fetch real GitHub issue and PR, create report and ledger receipt')
    run.add_argument('--output', required=True)
    run.add_argument('--snapshot', help='Offline export of an actual GitHub readback, not a synthetic fixture')
    sub.add_parser('latest', help='Recover latest completed report from the existing ledger')
    ui = sub.add_parser('serve', help='Serve a read-only local receipt page')
    ui.add_argument('--port', type=int, default=8791)
    args = cli.parse_args()
    try:
        if args.command == 'run':
            if args.snapshot:
                data = json.loads(Path(args.snapshot).read_text(encoding='utf-8'))
            else:
                data = live_observation()
            result = run_once(args.db, args.output, data)
        elif args.command == 'latest':
            result = latest_status(args.db)
        else:
            if not 1 <= args.port <= 65535:
                raise EvidenceError('invalid port')
            serve(args.db, args.port)
            return
        print(json.dumps(result, indent=2, sort_keys=True))
    except (EvidenceError, OSError, ValueError, sqlite3.DatabaseError) as error:
        print(json.dumps({'status': 'BLOCKED', 'error': str(error)}), file=sys.stderr)
        sys.exit(2)


if __name__ == '__main__':
    main()
