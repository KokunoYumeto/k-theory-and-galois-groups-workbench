#!/usr/bin/env python3
"""Freeze checked original artifacts after the documented human-readable gates.

This is a consistency/metadata program, not a mathematical verifier. The root
readings and the manuscript worker's page inspection are recorded separately.
"""
from pathlib import Path
import argparse,csv,hashlib,json,re

p=argparse.ArgumentParser()
p.add_argument('--completed-utc',required=True)
args=p.parse_args()
WORK=Path(__file__).resolve().parents[1]
OUT=WORK/'papers/02_tangents'
STEM='VOL_I_B_SECTIONS_02_tangents'
report=json.loads((OUT/(STEM+'_build_report.json')).read_text())
assert report['source_sha256']=='7de586a9eca8647004521a6b0d2d7ead4562b33c00d564fca43e897a87454746'
assert report['pdf_sha256']=='fd1e927ae6b24a573c35f79a011ed584f79a581a7a9d410f7be122a809d7e8b5'
assert report['pages']==21 and report['maximum_overfull_pt']==0 and not report['unresolved_references']
for suffix,key in [('.tex','source_sha256'),('.pdf','pdf_sha256')]:
    assert hashlib.sha256((OUT/(STEM+suffix)).read_bytes()).hexdigest()==report[key]
readings=(WORK/'audits/VOL_I_B_SECTIONS_root_tangent_readings.md').read_text()
assert report['source_sha256'] in readings and report['pdf_sha256'] in readings

with (OUT/(STEM+'_CROSSWALK.tsv')).open() as f:cross=list(csv.DictReader(f,delimiter='\t'))
assert len(cross)==24
by_id={}
for r in cross:
    for i in r['ledger_ids'].split(' ; '):by_id.setdefault(i,[]).append(r)
classification=WORK/'audits/VOL_I_B_SECTIONS_charp_classification.tsv'
with classification.open() as f:
    reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames;items=list(reader)
changed=[]
for item in items:
    if item['item_id'] not in by_id:continue
    rr=by_id[item['item_id']]
    item['proposed_paper']='02_tangents'
    item['decision_state']='printed with complete checked proof at explicit paper scope'
    item['merged_into']=' ; '.join(r['paper_label'] for r in rr)
    event_ids=sorted({e for r in rr for e in r['check'].split(' ; ')})
    item['current_check']='Current whole-printed-proof and named source/independent checks: '+' ; '.join(event_ids)
    item['credit']=' | '.join(dict.fromkeys(r['credit'] for r in rr))
    marker='Paper2 final crosswalk: '
    if marker not in item['notes']:
        item['notes']+=' '+marker+item['merged_into']+'. Published only at the precise hypotheses and credit stated there; no certification of neighbouring unprinted rows.'
    changed.append(item['item_id'])
with classification.open('w',newline='') as f:
    w=csv.DictWriter(f,fields,delimiter='\t');w.writeheader();w.writerows(items)

paths=[x for x in OUT.iterdir() if x.is_file() and x.suffix not in {'.aux','.log','.out'} and x.name!=STEM+'_MANIFEST.json']
relative=[
 'audits/VOL_I_B_SECTIONS_blind_tangent_reproof.md',
 'audits/VOL_I_B_SECTIONS_blind_tangent_correspondence_reproof.md',
 'audits/VOL_I_B_SECTIONS_blind_tangent_F46_reproof.md',
 'audits/VOL_I_B_SECTIONS_blind_tangent_F46_sources.tsv',
 'audits/VOL_I_B_SECTIONS_blind_tangent_F46_check_events.tsv',
 'audits/VOL_I_B_SECTIONS_blind_tangent_F46_manifest.json',
 'audits/VOL_I_B_SECTIONS_root_tangent_readings.md',
 'audits/VOL_I_B_SECTIONS_root_tangent_sources.md',
 'code/VOL_I_B_SECTIONS_verify_tangent_witnesses.py',
 'code/VOL_I_B_SECTIONS_verify_tangent_witnesses.json',
 'code/VOL_I_B_SECTIONS_blind_tangent_F46_checks.py',
 'code/VOL_I_B_SECTIONS_blind_tangent_F46_checks.json',
 'code/VOL_I_B_SECTIONS_02_tangents_records.py',
 'code/VOL_I_B_SECTIONS_02_tangents_freeze.py']
paths += [WORK/x for x in relative]
artifacts=[]
for x in sorted(set(paths)):
    data=x.read_bytes();artifacts.append(dict(path=str(x.relative_to(WORK)),bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
result=dict(frozen_utc=args.completed_utc,paper_status='complete at explicit crosswalk scope',
    paper_pages=21,all_pages_visually_inspected=True,overfull_boxes=0,
    unresolved_references=0,underfull_bibliography_lines=4,
    main_theorem_statement_first_reconstructions=3,printed_statement_environments=24,
    fresh_manuscript_worker_proof_checks=24,source_version_records=21,bibliography_entries=14,
    foreign_sources_included=False,classification_rows_updated=changed,artifacts=artifacts)
(OUT/(STEM+'_MANIFEST.json')).write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='artifacts'},indent=2))
