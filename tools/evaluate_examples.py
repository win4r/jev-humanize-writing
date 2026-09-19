#!/usr/bin/env python3
"""Optionally reevaluate the synthetic editorial cases with real TypeSafe calls."""
import argparse
from datetime import datetime, timezone
import getpass
import json
import os
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import editor
from jev_client import JevClient, ScanError


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True, help='New output directory; must not exist')
    parser.add_argument('--prompt-key', action='store_true', help='Read the key using hidden terminal input')
    parser.add_argument('--model', default='jev-1.13.0')
    parser.add_argument('--max-calls', type=int, default=32)
    args = parser.parse_args()
    if not 1 <= args.max_calls <= 32:
        parser.error('--max-calls must be between 1 and 32')
    try:
        if args.out.exists() or args.out.is_symlink():
            raise ScanError('Output directory must not exist')
        cases = json.loads((ROOT / 'examples/cases.json').read_text(encoding='utf-8'))
        cases += json.loads((ROOT / 'examples/holdout.json').read_text(encoding='utf-8'))
        key = getpass.getpass('TypeSafe API key (hidden): ') if args.prompt_key else os.environ.get('TYPESAFE_API_KEY', '')
        if not key.strip():
            raise ScanError('Set TYPESAFE_API_KEY or pass --prompt-key')
        args.out.mkdir(mode=0o700, parents=False, exist_ok=False)
        print('Sending synthetic source/revision text to https://api.typesafe.ai; API usage may incur charges.', file=sys.stderr)
        client = JevClient(key.strip(), model=args.model, max_calls=args.max_calls)
        summary = {'time_utc': datetime.now(timezone.utc).isoformat(),
                   'scope': 'Synthetic editorial examples; author-defined expectations are not an accuracy benchmark.',
                   'cases': [], 'requested_cases': len(cases)}
        for case in cases:
            before = client.attempts
            diagnosis_errors = []
            if case['id'] in ('zh_experiment', 'formal_already_good'):
                diagnosis = editor.diagnose(case['source'], case['brief'], client)
                editor.write_new(args.out / (case['id'] + '.diagnosis.json'), diagnosis)
                diagnosis_errors = diagnosis['errors']
            report = editor.compare(case['source'], case['candidates'], case['brief'], client=client)
            editor.write_new(args.out / (case['id'] + '.review.json'), report)
            item = {'id': case['id'], 'expectation': case['expected'], 'status': report['status'],
                    'recommendation': report['recommendation'], 'http_attempts': client.attempts - before,
                    'errors': diagnosis_errors + report['errors'],
                    'candidates': {name: {'status': c['status'], 'guard_passed': c['guard']['passed'],
                        'risk_probabilities': c.get('semantic_risks'), 'fidelity_check': c.get('fidelity_check'),
                        'preference': c.get('judgments', {}).get('preference'),
                        'source_directness': c.get('judgments', {}).get('source_directness'),
                        'revision_directness': c.get('judgments', {}).get('revision_directness')}
                        for name, c in report['candidates'].items()}}
            summary['cases'].append(item)
            print(json.dumps({'case': case['id'], 'status': report['status'],
                              'recommendation': report['recommendation']}, ensure_ascii=False), flush=True)
            if client.disabled or client.attempts >= client.max_calls:
                break
        summary['api'] = editor.client_meta(client)
        summary['complete'] = len(summary['cases']) == len(cases) and not any(c['errors'] for c in summary['cases'])
        editor.write_new(args.out / 'summary.json', summary)
        print(json.dumps(summary['api']), flush=True)
        return 0 if summary['complete'] else 3
    except (ScanError, OSError, ValueError) as error:
        detail = str(error) if isinstance(error, ScanError) else type(error).__name__
        print('Evaluation failed: ' + detail, file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
