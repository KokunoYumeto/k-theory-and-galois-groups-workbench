#!/usr/bin/env python3
"""Freeze the personally completed 20-page paper04 visual inspection."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / 'VOL_I_B_SECTIONS_work'
PAPER = WORK / 'papers/04_charp'
AUDIT = WORK / 'audits'
STEM = 'VOL_I_B_SECTIONS_04_charp'
PREFIX = 'VOL_I_B_SECTIONS_charp04_visual_v1'
MODEL = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed; paper04 assembler'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

for suffix in ['.md', '_manifest.json', '_check_events.tsv', '_freeze.json']:
    if (AUDIT / (PREFIX + suffix)).exists():
        raise SystemExit('Refusing to replace frozen record: ' + PREFIX + suffix)

source = PAPER / (STEM + '.tex')
pdf = PAPER / (STEM + '.pdf')
assert sha(source) == 'beeeb07874ff4ce09d1a06ae1d4597fb0034ee412501fd573dd97148a7bec0c5'
assert sha(pdf) == 'c3ae8901b267252ea798ffbe622857b0af800e08e8f90561e35f38350388956f'
expert = AUDIT / 'VOL_I_B_SECTIONS_charp04_source_expert_audit.md'
assert sha(expert) == 'd5030e9db96b668ff696694120af0f8d57a91b58545dffa1fbc4c39b737e39d0'
render_path = ROOT / 'VOL_I_B_SECTIONS_tmp/charp_visual_v1/render_manifest.json'
render = json.loads(render_path.read_text())
assert render['pdf_sha256'] == sha(pdf)
assert [p['page'] for p in render['pages']] == list(range(1,21))
for page in render['pages']:
    path = ROOT / page['path']
    assert sha(path) == page['sha256']
    assert path.stat().st_size == page['bytes']

now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
notes = {
 1: 'Title, empty author line, abstract, opening definitions and footer clear.',
 2: 'Lettered main statements, quotient hypotheses and literature distinction readable.',
 3: 'Complete proof overview readable; integral Kummer identity and proposition references fit.',
 4: 'Kummer lemma displays, proof and following point-Kummer statement fit.',
 5: 'Proof continuation, generalized-Jacobian paragraph, normalizer lemma and new section clear.',
 6: 'Frattini/Magnus proof, relative quotient definitions and exact sequences fit.',
 7: 'Finite-core proof and specialization statement/proof fit; bottom continuation clears footer.',
 8: 'Arithmetic fibre and boundary statement, root-stack notation and sequences readable.',
 9: 'Heisenberg display, cusp transport, section heading and open-subgroup proof fit.',
10: 'Long compactification proposition and finite-core proof readable; no clipped formulas.',
11: 'Quotient isomorphisms, Frobenius polynomial and double-coset formula fit.',
12: 'Point-recognition argument and orientation proposition start have clear spacing.',
13: 'Numbered difference identity, cohomology formulas and orientation proof fit.',
14: 'Evaluation lemma and support-field lemma clear; proof continuation unobstructed.',
15: 'Support-field conclusion and Kummer-cover proof readable, including tower notation.',
16: 'Weil inequality, cusp criterion, Theorem A proof and covering proposition fit.',
17: 'Cover compatibility, specialization proof and Theorem B proof start readable.',
18: 'Affine reductions and characteristic-zero corollary fit; scope section begins clearly.',
19: 'Scope conclusion, method disclosure, linked availability and bibliography entries readable.',
20: 'Final two bibliography entries and URLs clear; short natural bibliography tail has no clipping.'
}
manifest = {
 'paper': '04_charp', 'frozen_at_utc': now,
 'model': 'GPT-6 Astra (OpenAI)', 'mode': 'ChatGPT Pro', 'effort': 'not exposed',
 'human_check': False, 'check_type': 'editorial personal all-page visual inspection',
 'source_sha256': sha(source), 'pdf_sha256': sha(pdf), 'pdf_bytes': pdf.stat().st_size,
 'page_count': 20, 'renderer': render['renderer'], 'dpi': render['dpi'],
 'render_manifest_sha256': sha(render_path),
 'personally_displayed_and_inspected_pages': list(range(1,21)),
 'result': 'PASS; no visual revision required',
 'mathematical_proof_credit': False,
 'independent_finite_field_reconstruction': 'OPEN; unchanged by this editorial record',
 'pages': [dict(p, personal_inspection='PASS', observation=notes[p['page']]) for p in render['pages']]
}
write_json(AUDIT / (PREFIX + '_manifest.json'), manifest)
rows = '\n'.join('|%d|%s|%s|' % (p['page'], p['sha256'], notes[p['page']]) for p in render['pages'])
record = f'''# Paper04: complete personal visual inspection, version 1

Frozen: {now}. Reviewer: {MODEL}. No human checking.

## Exact object and method

The reviewer personally displayed and inspected every individual rendered page 1–20 of the exact 20-page PDF, rather than treating successful compilation, text extraction or render hashes as a visual check. Pages 1–4 were displayed in the preceding inspection; pages 5–20 were individually displayed in subsequent two-page calls. An earlier attempted four-page display of pages 5–8 was truncated and was not counted; all four were subsequently displayed and inspected successfully.

Source SHA-256: {sha(source)}.

PDF SHA-256: {sha(pdf)}. PDF bytes: {pdf.stat().st_size}.

Rendering: {render['renderer']}, {render['dpi']} dpi. The attached manifest binds every rendered PNG, with byte size and SHA-256, to this PDF. Existing render bytes were re-hashed at freezing. The source/expert audit remains unchanged at SHA-256 {sha(expert)}.

## Outcome

PASS for all 20 pages. No clipped text, collisions, unreadable displayed mathematics, damaged glyphs, misplaced page numbers, or unusable reference layout was observed. Long exact sequences, superscripts, subgroup quotients and the Frobenius/Weil displays remain within the text area. Proof continuations are readable. The last page is a natural short bibliography continuation; its two entries are complete and readable. No source or PDF change was required by this inspection.

This is an editorial visual check, not a mathematical proof reconstruction. The separate source-guided expert check and parent reading have distinct provenance. The independent statement-only reconstruction of the finite-field nonabelian theorem remains OPEN; this record does not close it, certify final release, or relabel any earlier failed or conditional attempt.

## Individual page evidence

|Page|Rendered PNG SHA-256|Personal observation|
|---|---|---|
{rows}

## Event and future changes

Event VOL-I-B-CHARP4-023 has statement identifier PAPER:04_charp:visual_v1 and type editorial personal all-page visual inspection. The record, manifest and event file are frozen separately from the original source/expert audit. A later PDF change requires comparison of all page-render hashes against this exact baseline, and personal inspection of every changed final page; this inspection may only be carried forward on pages proved visually unchanged at the same rendering settings.
'''
(AUDIT / (PREFIX + '.md')).write_text(record)
with (AUDIT / (PREFIX + '_check_events.tsv')).open('w', newline='') as stream:
    writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
    writer.writerow(['event_id','statement_id','date','who','type','outcome','record'])
    writer.writerow(['VOL-I-B-CHARP4-023','PAPER:04_charp:visual_v1','2026-11-30',MODEL,
       'editorial personal all-page visual inspection',
       'PASS: all 20 individual pages personally displayed and inspected at PDF SHA-256 '+sha(pdf)+'. No visual revision required. No proof-reconstruction credit; finite-field independent gate remains open.',
       'audits/'+PREFIX+'.md'])

status = f'''# Paper04 verification status

Snapshot: {now}. GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed. No human checking.

|Gate|Status|Evidence|
|---|---|---|
|Original proof-chain readings|PASS at named whole spans|Charp, root, tripod and assembled expert records|
|Assembled expert reading|PASS|VOL-I-B-CHARP4-021; source {sha(source)}|
|Finite-field statement-only reconstruction|OPEN|Separate worker; no successful outcome assumed|
|Parent newcomer/argument reading|Whole initial source and entire final revision diff reported PASS by parent; parent-owned freeze to follow|Separate parent record|
|Primary sources|PASS at cited portions|SOURCE_LOCATORS and source_verification; parent separately verified Milne §8/Proposition 9.1|
|Portable build|PASS, 20 pages; zero overfull/underfull/unresolved|PDF {sha(pdf)}|
|All-page personal visual check|PASS, all pages 1–20|VOL-I-B-CHARP4-023; {PREFIX}.md|
|Parent final visual reading|PARENT-OWNED; not claimed here|Separate parent record|
|Global classification and filing|PARENT-OWNED|No global file modified|

This is not a final-completion declaration. Earlier failed or conditional reconstruction records remain preserved. Source/expert and visual freezes are distinct from the open independent-reconstruction gate.
'''
for name in ['CHECK_STATUS','VERIFICATION']:
    (PAPER / (STEM+'_'+name+'.md')).write_text(status)
deposit = PAPER / (STEM+'_DEPOSIT.md')
text = deposit.read_text().replace(
 '**Status:** Assembled, source-checked and cleanly built; not final. Independent finite-field reconstruction and final editorial gates remain open.',
 '**Status:** Assembled, source-checked, cleanly built and personally visually checked on all 20 pages; not final. Independent finite-field reconstruction remains open; the parent final reading record is separate.')
text = text.replace('effort not exposed,30November2026', 'effort not exposed, 30 November 2026')
deposit.write_text(text)
local_manifest_path = PAPER / (STEM+'_MANIFEST.json')
local_manifest = json.loads(local_manifest_path.read_text())
local_manifest['date'] = now
local_manifest['status'] = 'assembled_source_expert_build_visual_pass_independent_finite_field_gate_open'
local_manifest['visual'] = 'PASS: all 20 pages personally inspected; VOL-I-B-CHARP4-023'
local_manifest['visual_record'] = 'audits/'+PREFIX+'.md'
local_manifest['visual_record_sha256'] = sha(AUDIT/(PREFIX+'.md'))
local_manifest['visual_manifest_sha256'] = sha(AUDIT/(PREFIX+'_manifest.json'))
local_manifest['parent_reading'] = 'Parent reported whole initial source and complete final diff PASS; separate parent-owned record to follow.'
for item in local_manifest['files']:
    path = PAPER / item['name']
    item['sha256'] = sha(path)
    item['bytes'] = path.stat().st_size
write_json(local_manifest_path,local_manifest)
freeze = {'frozen_at_utc':now,'model':MODEL,'files':[]}
for suffix in ['.md','_manifest.json','_check_events.tsv']:
    path = AUDIT/(PREFIX+suffix)
    freeze['files'].append({'path':str(path.relative_to(WORK)),'sha256':sha(path),'bytes':path.stat().st_size})
freeze['unchanged_source_expert_audit_sha256'] = sha(expert)
write_json(AUDIT/(PREFIX+'_freeze.json'),freeze)
print(json.dumps(freeze,indent=2))
print('Freeze file SHA-256:',sha(AUDIT/(PREFIX+'_freeze.json')))
print('Paper manifest SHA-256:',sha(local_manifest_path))
