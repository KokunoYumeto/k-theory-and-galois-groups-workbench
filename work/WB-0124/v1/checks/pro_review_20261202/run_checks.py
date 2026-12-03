#!/usr/bin/env python3
"""Portable offline checks for E_IA_00_GT2; archived evidence is never overwritten.

GPT-6 Astra Pro (OpenAI), 2 December 2026. Separate mode/effort not exposed.
Default: rerun all three programs, including the expensive degree-12 Lie run.
--quick: rerun only series/depth suites; --verify-only: check archived evidence.
Archive verification is an integrity check, not a fresh full-pentagon evaluation.
"""
from pathlib import Path
import argparse
import datetime
import gzip
import hashlib
import importlib.metadata
import json
import os
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PROTECTED = ('programs', 'results', 'matrices', 'receipts', 'reports', 'logs')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def stable(value):
    """Discard execution timings only; every mathematical field must match."""
    if isinstance(value, dict):
        return {key: stable(item) for key, item in value.items()
                if key not in ('seconds', 'elapsed_seconds')}
    if isinstance(value, list):
        return [stable(item) for item in value]
    return value


def read_json(path):
    return json.loads(path.read_text())


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def verify_manifest():
    entries = []
    for line in (HERE / 'MANIFEST.sha256').read_text().splitlines():
        expected, name = line.split('  ', 1)
        relative = Path(name)
        require(not relative.is_absolute() and '..' not in relative.parts,
                'Unsafe manifest path: ' + name)
        path = HERE / relative
        require(path.is_file() and digest(path) == expected,
                'Manifest mismatch: ' + name)
        entries.append(name)
    require(len(entries) == len(set(entries)), 'Duplicate manifest entry')
    return len(entries)


def verify_matrix_payloads(result, matrix_dir):
    verified = []
    for degree in result['degrees']:
        n = degree['degree']
        path = matrix_dir / ('degree_%d.json.gz' % n)
        payload = gzip.decompress(path.read_bytes())
        actual = hashlib.sha256(payload).hexdigest()
        require(actual == degree['matrix_and_witness_sha256'],
                'Matrix payload mismatch at degree %d' % n)
        matrix = json.loads(payload)
        require(matrix['degree'] == n, 'Matrix degree mismatch')
        require(len(matrix['basis']) == degree['lyndon_dimension'],
                'Matrix basis dimension mismatch')
        require(len(matrix['matrix']) == degree['retained_equation_rows'],
                'Matrix row count mismatch')
        require(len(matrix['row_keys']) == len(matrix['matrix']),
                'Matrix row labels mismatch')
        require(all(len(row) == len(matrix['basis'])
                    for row in matrix['matrix']), 'Matrix row width mismatch')
        verified.append({'degree': n, 'uncompressed_sha256': actual})
    return verified


def verify_archives():
    manifest_count = verify_manifest()
    expected_degrees = list(range(2, 13))
    author = read_json(HERE / 'results/lie_results.json')
    reviewer = read_json(HERE / 'results/lie_reviewer_replay.json')
    require(author['status'] == reviewer['status'] == 'PASS',
            'A complete Lie execution did not pass')
    require([item['degree'] for item in author['degrees']] == expected_degrees,
            'Incomplete degree range in author archive')
    require(stable(author) == stable(reviewer),
            'Author and separate reviewer Lie results differ')
    matrices = verify_matrix_payloads(author, HERE / 'matrices')
    pairs = [('series_results.json', 'series_reviewer_replay.json'),
             ('depth_coordinates.json', 'depth_reviewer_replay.json')]
    for original, replay in pairs:
        require(stable(read_json(HERE / 'results' / original)) ==
                stable(read_json(HERE / 'results' / replay)),
                'Author/reviewer result mismatch: ' + original)
    return {'manifest_files_verified': manifest_count,
            'separate_replay_results_match_excluding_timings': True,
            'uncompressed_matrix_payloads': matrices}


def execute(script, command_args, output, expected, logs):
    command = [sys.executable, '-B', str(HERE / 'programs' / script)] + command_args
    env = dict(os.environ)
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    env.pop('PYTHONOPTIMIZE', None)  # Preserve the programs' mathematical assertions.
    print('Running ' + script + ' ...', flush=True)
    stdout_path, stderr_path = logs / (script + '.stdout.txt'), logs / (script + '.stderr.txt')
    with stdout_path.open('w') as stdout, stderr_path.open('w') as stderr:
        result = subprocess.run(command, cwd=logs, env=env,
                                stdout=stdout, stderr=stderr)
    require(result.returncode == 0, script + ' failed; inspect ' + str(stderr_path))
    actual = read_json(output)
    require(stable(actual) == stable(read_json(expected)),
            script + ' differs from archived mathematics')
    record = {'script': script, 'script_sha256': digest(HERE / 'programs' / script),
              'exit_code': result.returncode, 'stable_result_matches_archive': True,
              'output_sha256': digest(output)}
    print(script + ': PASS', flush=True)
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--verify-only', action='store_true')
    modes.add_argument('--quick', action='store_true')
    parser.add_argument('--output-dir', type=Path, default=HERE / 'replay')
    args = parser.parse_args()
    out = args.output_dir.resolve()
    protected = [(HERE / name).resolve() for name in PROTECTED]
    require(out != HERE and out not in HERE.parents and
            not any(out == path or path in out.parents for path in protected),
            'Choose a separate replay/validation output directory')
    archive = verify_archives()
    out.mkdir(parents=True, exist_ok=True)
    runs = []
    if not args.verify_only:
        for script, name in [('check_gt2_series.py', 'series_results.json'),
                             ('check_depth_coordinates.py', 'depth_coordinates.json')]:
            runs.append(execute(script, ['--output', str(out / name)],
                                out / name, HERE / 'results' / name, out))
        if not args.quick:
            lie = out / 'lie_output'
            runs.append(execute('check_gt2_lie.py', ['--output-dir', str(lie)],
                                lie / 'lie_results.json', HERE / 'results/lie_results.json', out))
            verify_matrix_payloads(read_json(lie / 'lie_results.json'), lie / 'matrices')
    packages = {}
    for name in ('python-flint', 'sympy'):
        try:
            packages[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            packages[name] = 'not installed; allowed for archive-only verification'
    scope = ('archive integrity and prior replay comparison only' if args.verify_only
             else 'archive integrity plus new series/depth replay only; no new Lie replay'
             if args.quick else 'archive integrity plus all three new program executions')
    receipt = {'paper_id': 'E_IA_00_GT2', 'status': 'PASS', 'scope': scope,
               'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
               'python': sys.version, 'dependencies': packages,
               'runner_sha256': digest(Path(__file__).resolve()),
               'archive_checks': archive, 'new_executions': runs}
    (out / 'REPLAY_RECEIPT.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print('PASS: ' + scope, flush=True)
    print('Receipt: ' + str(out / 'REPLAY_RECEIPT.json'), flush=True)


if __name__ == '__main__':
    main()
