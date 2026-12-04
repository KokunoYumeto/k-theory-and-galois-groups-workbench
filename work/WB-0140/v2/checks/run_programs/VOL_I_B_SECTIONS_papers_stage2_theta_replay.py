#!/usr/bin/env python3
"""Replay the eight self-contained theta checks from the restored task tree.

Each check is copied into two different empty temporary directories. The two
stdout byte strings must agree. No earlier check receipt counts as a new run.
The original scripts are unchanged input files and are restored by RESTORE.py;
the outgoing ZIP deliberately does not duplicate them.
"""
import argparse
import concurrent.futures
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

SCRIPTS = [
    'papers/05_theta/VOL_I_B_SECTIONS_papers_theta_primitive_check.py',
    'papers/05_theta/VOL_I_B_SECTIONS_papers_theta_rankone_check.py',
    'papers/05_theta/VOL_I_B_SECTIONS_papers_theta_referee_check.py',
    'code/theta_checks.py',
    'code/theta_rational_tests.py',
    'code/theta_twist_orders.py',
    'code/theta_pointed_covers.py',
    'code/primitive_referee/check.py',
]

def sha(b):
    return hashlib.sha256(b).hexdigest()

def replay(base, relative):
    source = base / relative
    data = source.read_bytes()
    outputs = []
    durations = []
    for iteration in (1, 2):
        with tempfile.TemporaryDirectory(prefix='vol_ib_theta_clean_') as folder:
            target = Path(folder) / source.name
            target.write_bytes(data)
            started = time.monotonic()
            result = subprocess.run([sys.executable, target.name], cwd=folder,
                                    capture_output=True, timeout=600)
            durations.append(round(time.monotonic() - started, 3))
            if result.returncode:
                raise RuntimeError(f'{relative} run {iteration}: '
                                   + result.stderr.decode(errors='replace'))
            outputs.append(result.stdout)
    if outputs[0] != outputs[1]:
        raise RuntimeError(f'non-reproducible stdout: {relative}')
    return dict(script=relative, source_sha256=sha(data), runs=2,
                exit_codes=[0, 0], isolated=True, identical_stdout=True,
                stdout_sha256=sha(outputs[0]), elapsed_seconds=durations,
                stdout=outputs[0].decode())

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        records = list(pool.map(lambda p: replay(args.base, p), SCRIPTS))
    result = dict(stage='2', checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode',
                  date='2026-12-03', python=sys.version, records=records)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    for row in records:
        print(row['script'], 'PASS twice', row['stdout_sha256'])

if __name__ == '__main__':
    main()
