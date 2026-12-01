#!/usr/bin/env python3
"""Record the completed independent F46 reproof and hash its own artifacts."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json

work=Path(__file__).resolve().parents[1]
eid='E:LM6_POINTS_AS_SECTIONS:st:F.46'
ledger=work.parent/'VOL_I_B_SECTIONS_source/RESULTS_LEDGER_20261128/tables/ENTRIES.tsv'
with ledger.open(newline='',encoding='utf-8-sig') as f:
    assert any(row['eid']==eid for row in csv.DictReader(f,delimiter='\t'))
record={
 'event_id':'VOL-I-B-FERMAT-036',
 'statement_id':eid,
 'date':'2026-11-30',
 'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed; Fermat auditor in a separate statement-first role',
 'type':'independent reproof',
 'outcome':'Supplied F46 reconstructed from statement and primary literature without opening LM6 proof or tangent outlines. Proved16mu(K) containment for arbitrary unequal positive degrees and arbitrary completed cusp parameters, exact±16 overQ for(1,2) and union of unequal degrees, equal-degree failure, and s2 counterexample using grantedF45 only for its open-Hom membership. Rational commensurator and explicit covers derived before reading Filom; external anabelian theorem carried. Both witnesses rerun exactly.',
 'record':'audits/VOL_I_B_SECTIONS_blind_tangent_F46_reproof.md'
}
target=work/'audits/VOL_I_B_SECTIONS_blind_tangent_F46_check_events.tsv'
with target.open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(record),delimiter='\t')
    writer.writeheader();writer.writerow(record)
files=list((work/'audits').glob('VOL_I_B_SECTIONS_blind_tangent_F46*'))
files+=list((work/'code').glob('VOL_I_B_SECTIONS_blind_tangent_F46*'))
files=[p for p in files if p.is_file() and not p.name.endswith('_manifest.json')]
rows=[]
for path in sorted(files):
    data=path.read_bytes()
    rows.append({'path':str(path.relative_to(work)),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
result={'completed_utc':datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC'),
        'statement_id':eid,'status':'reproved at supplied scope',
        'original_F46_proof_read':False,'artifacts':rows,'foreign_source_bytes_included':False}
(work/'audits/VOL_I_B_SECTIONS_blind_tangent_F46_manifest.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'completed_utc':result['completed_utc'],'event_id':record['event_id'],'files':len(rows),'reproof_sha256':next(r['sha256'] for r in rows if r['path']==record['record'])},indent=2))
