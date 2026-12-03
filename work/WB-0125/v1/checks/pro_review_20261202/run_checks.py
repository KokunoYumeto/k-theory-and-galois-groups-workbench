#!/usr/bin/env python3
"""GPT-6 Astra Pro: portable offline replay, preserving all archived outputs."""
from pathlib import Path
import argparse,datetime,hashlib,json,os,shutil,subprocess,sys,tempfile
HERE=Path(__file__).resolve().parent
RUNS=[('check_ab_groups.py','ab_group_results.json'),('check_dessins_elliptic.py','dessins_elliptic_results.json'),('check_dihedral_and_quadratic.py','dihedral_quadratic_results.json'),('check_matrix_targets.py','matrix_targets_results.json'),('check_coinvariants.py','coinvariants_results.json'),('check_cyclic_linear.py','cyclic_linear_results.json'),('check_pentagon_series.py','pentagon_series_results.json'),('check_free_lie.py','free_lie_results.json')]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def stable(x):
    if isinstance(x,dict):return {k:stable(v) for k,v in x.items() if k!='elapsed_seconds'}
    if isinstance(x,list):return [stable(v) for v in x]
    return x

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output-dir',type=Path,default=HERE/'replay');ap.add_argument('--gp',default='gp',help='PARI/GP executable, command name or absolute path');ap.add_argument('--skip-pari',action='store_true',help='Explicitly run only Python checks; this does not replay the four PARI certifications.');args=ap.parse_args()
    gp=shutil.which(args.gp)
    if not args.skip_pari and gp is None:ap.error('PARI/GP not found: pass --gp /path/to/gp, or explicitly select --skip-pari for Python-only checks.')
    out=args.output_dir.resolve()
    if out==HERE or out in [HERE/'programs',HERE/'results',HERE/'receipts',HERE/'reports',HERE/'matrices']:ap.error('Select a separate replay output directory.')
    out.mkdir(parents=True,exist_ok=True);records=[]
    with tempfile.TemporaryDirectory(prefix='shadows-replay-') as tmp:
        work=Path(tmp)
        for p in (HERE/'programs').iterdir():shutil.copy2(p,work/p.name)
        for script,result in RUNS:
            command=[sys.executable,'-B',str(work/script)]
            env=dict(os.environ);env['PYTHONDONTWRITEBYTECODE']='1'
            run=subprocess.run(command,cwd=work,text=True,capture_output=True,env=env)
            (out/(script+'.stdout.txt')).write_text(run.stdout);(out/(script+'.stderr.txt')).write_text(run.stderr)
            if run.returncode:raise RuntimeError(f'{script} failed; see replay logs in {out}')
            actual=json.loads((work/result).read_text());expected=json.loads((HERE/'results'/result).read_text())
            if stable(actual)!=stable(expected):raise AssertionError(f'{script}: result differs from the archived result apart from elapsed time')
            shutil.copy2(work/result,out/result)
            records.append({'script':script,'script_sha256':digest(HERE/'programs'/script),'exit_code':run.returncode,'archived_result_match_excluding_elapsed':True,'output_sha256':digest(out/result)})
            print(script+': PASS',flush=True)
        if not args.skip_pari:
            script='certify_class_numbers.gp';run=subprocess.run([gp,'-fq',str(work/script)],cwd=work,text=True,capture_output=True)
            (out/'pari_class_numbers.txt').write_text(run.stdout);(out/'pari_stderr.txt').write_text(run.stderr)
            if run.returncode or run.stdout.strip()!=(HERE/'results/class_numbers_replay_by_recursion.txt').read_text().strip():raise AssertionError('PARI certificate replay differs or failed')
            records.append({'script':script,'script_sha256':digest(HERE/'programs'/script),'gp_executable':gp,'exit_code':run.returncode,'archived_stdout_match':True,'output_sha256':digest(out/'pari_class_numbers.txt')})
            print(script+': PASS',flush=True)
    receipt={'who':'GPT-6 Astra Pro portable replay runner','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'python':sys.version,'status':'PASS','scope':'all Python suites and PARI certificates' if not args.skip_pari else 'Python suites only; PARI explicitly skipped','runs':records}
    (out/'REPLAY_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print('Replay receipt: '+str(out/'REPLAY_RECEIPT.json'),flush=True)
if __name__=='__main__':main()
