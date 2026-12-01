#!/usr/bin/env python3
"""Record the exposed paper04 credit revision without replacing earlier freezes."""
from pathlib import Path
from datetime import datetime, timezone
import csv, difflib, hashlib, json, re

ROOT = Path('/workspace/scratch/fd3ec2d340f3')
WORK = ROOT / 'VOL_I_B_SECTIONS_work'
PAPER = WORK / 'papers/04_charp'
AUDIT = WORK / 'audits'
BASE = ROOT / 'VOL_I_B_SECTIONS_tmp/charp_credit_revision_baseline'
STEM = 'VOL_I_B_SECTIONS_04_charp'
REV = 'VOL_I_B_SECTIONS_charp04_credit_revision_20261130'
VIS = 'VOL_I_B_SECTIONS_charp04_visual_v2_credit'
MODEL = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed; paper04 assembler'
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
DATE = '2026-11-30'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def putjson(p, value):
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

for p in [AUDIT/(REV+'.md'), AUDIT/(REV+'_manifest.json'), AUDIT/(REV+'_sources.json'),
          AUDIT/(REV+'_check_events.tsv'), AUDIT/(REV+'_freeze.json'),
          AUDIT/(REV+'.diff'), AUDIT/(VIS+'.md'), AUDIT/(VIS+'_manifest.json')]:
    assert not p.exists(), 'Refusing to overwrite additive freeze: ' + str(p)

source = PAPER/(STEM+'.tex')
pdf = PAPER/(STEM+'.pdf')
assert sha(source) == 'b91b1c9d40370a889e09406231c04c4a161764890e771c241cc04099c459212a'
assert sha(pdf) == 'ef15ad33e299c6f4b3d92b58889199791bee92fd2c335bb6e59eafd3fd88a4f2'
assert sha(BASE/(STEM+'.tex')) == 'beeeb07874ff4ce09d1a06ae1d4597fb0034ee412501fd573dd97148a7bec0c5'
assert sha(BASE/(STEM+'.pdf')) == 'c3ae8901b267252ea798ffbe622857b0af800e08e8f90561e35f38350388956f'
prior_frozen = {
 'VOL_I_B_SECTIONS_charp04_source_expert_audit.md':
 'd5030e9db96b668ff696694120af0f8d57a91b58545dffa1fbc4c39b737e39d0',
 'VOL_I_B_SECTIONS_charp04_visual_v1.md':
 'd734e020893dc95f3bfa290ebe16e683862af9b1ad5b050d03222bfcb45f25fd',
 'VOL_I_B_SECTIONS_charp04_visual_v1_manifest.json':
 '1a371dbfca29b98d7a6ba3f520fff6726edeaa10fef4ebb2e509c1b4b5a2bffa',
 'VOL_I_B_SECTIONS_charp04_visual_v1_check_events.tsv':
 'fd5b03e1d3f7fc7a88e35f2eeac6a7bee446f4e7d602e9eaf9d6dd2456f6bc91',
 'VOL_I_B_SECTIONS_charp04_visual_v1_freeze.json':
 '0db68f163f13f01352927116c383cba691106ee09ca6099e7cfe261a21e48c10'
}
for name, expected in prior_frozen.items():
    assert sha(AUDIT/name) == expected, name
old = (BASE/(STEM+'.tex')).read_text()
new = source.read_text()
unchanged = []
for name, first, last in [
 ('Groups and both main statements',r'\subsection{Groups, sections, and the two main theorems}',r'\subsection{Earlier results and the contribution here}'),
 ('Kummer lemmas through the relative arithmetic-fibre proof',r'\section{Kummer classes and section normalizers}',r'\begin{proposition}[The diagonal boundary'),
 ('Every subsequent proof and the method note',r'\section{Finite covers, compactification, and point recognition}',r'\begin{thebibliography}')
]:
    a = old[old.index(first):old.index(last)]
    b = new[new.index(first):new.index(last)]
    assert a == b, name
    unchanged.append({'description':name,'sha256':hashlib.sha256(b.encode()).hexdigest(),
                      'old_lines':[old[:old.index(first)].count('\n')+1,old[:old.index(last)].count('\n')],
                      'new_lines':[new[:new.index(first)].count('\n')+1,new[:new.index(last)].count('\n')]})
old_lines, new_lines = old.splitlines(keepends=True), new.splitlines(keepends=True)
diff = ''.join(difflib.unified_diff(old_lines,new_lines,fromfile='paper04/previous_frozen_source.tex',
                                  tofile='paper04/credit_revision_source.tex'))
(AUDIT/(REV+'.diff')).write_text(diff)
changes = []
for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(a=old_lines,b=new_lines,autojunk=False).get_opcodes():
    if tag != 'equal':
        changes.append({'operation':tag,'old_first_line':i1+1,'old_last_line':i2,
                        'new_first_line':j1+1,'new_last_line':j2})

report = json.loads((PAPER/(STEM+'_build_report.json')).read_text())
assert report['source_sha256'] == sha(source) and report['pdf_sha256'] == sha(pdf)
assert report['pages'] == 20 and report['overfull_boxes'] == 0
assert report['underfull_boxes'] == 0 and not report['unresolved_references']
render = json.loads((ROOT/'VOL_I_B_SECTIONS_tmp/charp_visual_v2_credit/render_manifest.json').read_text())
assert render['pdf_sha256'] == sha(pdf)
assert len(render['pages']) == 20
changed = [p['page'] for p in render['pages'] if not p['unchanged_from_v1']]
same = [p['page'] for p in render['pages'] if p['unchanged_from_v1']]
assert changed == list(range(1,12))+[20]
assert same == list(range(12,20))
for page in render['pages']:
    assert sha(ROOT/page['path']) == page['sha256']

def source_entry(key,filename,url,locators,use,status,webrefs,text_spans):
    path = ROOT/filename
    return {'key':key,'url':url,'opened_locators':locators,'used_for':use,'status':status,
            'sha256':sha(path),'bytes':path.stat().st_size,
            'representation_note':'Primary research copy remains outside the deliverable tree.',
            'verification_record':'audits/'+REV+'.md',
            'local_research_path':filename,'web_references':webrefs,'text_read_spans':text_spans}

extra_sources = [
 source_entry('Mochizuki2007',
 'VOL_I_B_SECTIONS_tmp/relative_cr_blind/Mochizuki_Absolute_Anabelian_Cuspidalizations_2007.pdf',
 'https://www.kurims.kyoto-u.ac.jp/~motizuki/Absolute%20Anabelian%20Cuspidalizations.pdf',
 'June 2007 AMS-TeX author version: prime-set conventions pp.5–6; configuration-group definition p.11; Proposition1.8(ii) and its argument pp.14–15; diagonal boundary paragraph p.20 before Proposition1.12; pre-Proposition3.8 discussion p.63; complete Theorem3.10 statement pp.73–74.',
 'Known maximal cuspidally pro-r transport theorem; standard diagonal boundary model; exact scope comparison only for the conflicting full configuration-fibre assertion.',
 'Opened by this assembler, full cited statements/definitions read in local primary extraction; p.74 also personally displayed. No claim to re-prove or audit the whole deep reconstruction proof.',
 ['turn459092419view0'],
 ['240–267','510–550','665–790','1045–1105','3670–3723','4430–4540; complete theorem statement, only opening of proof']),
 source_entry('Mochizuki2007LaTeX',
 'VOL_I_B_SECTIONS_tmp/relative_cr_blind/Mochizuki_Absolute_Anabelian_Cuspidalizations_LaTeX.pdf',
 'https://www.kurims.kyoto-u.ac.jp/~motizuki/Absolute%20Anabelian%20Cuspidalizations%20(LaTeX%20version).pdf',
 'Complete Theorem3.1 statement, author LaTeX version pp.80–81; same theorem as AMS-TeX Theorem3.10.',
 'Independent primary version/numbering comparison; journal metadata also verified in Saidi–Tamagawa2009 reference [Mochizuki2], p.185.',
 'Opened by this assembler; complete theorem statement compared. This is not a new independent proof.',
 ['turn231102260view0'],['4750–4846; complete theorem statement, only opening of proof']),
 source_entry('Mochizuki2014',
 'VOL_I_B_SECTIONS_tmp/relative_cr_blind/Mochizuki_Cuspidalizations_comments_2014-02-20.pdf',
 'https://www.kurims.kyoto-u.ac.jp/~motizuki/Absolute%20Anabelian%20Cuspidalizations%20(comments).pdf',
 'February 2014 correction note, all items(1)–(4), pp.1–2, read completely.',
 'Correction/version control: the note does not amend the cited configuration-fibre statements.',
 'Full note opened and read by this assembler. Its corrected quasi-point-theoretic argument is not substituted for an independent reconstruction of Theorem A.',
 ['turn459092419view1'],['Entire comments_root_read.txt, '+str(len((ROOT/'VOL_I_B_SECTIONS_tmp/relative_cr_blind/comments_root_read.txt').read_text().splitlines()))+' lines']),
 source_entry('SaidiTamagawa2009_credit_revision',
 'VOL_I_B_SECTIONS_tmp/charp_second/saidi_tamagawa_2009_published.pdf',
 'https://www.kurims.kyoto-u.ac.jp/~prims/pdf/45-1/45-1-5.pdf',
 'Published 2009 PDF: Definition2.1 and quotient conventions pp.158–159; complete Theorem2.6 including citation proof p.164; complete Remark3.14 pp.177–178; bibliography [Mochizuki2] p.185.',
 'Explicit restatement of known maximal cuspidally pro-r transport and its geometric inner ambiguity; full configuration-fibre scope comparison.',
 'Full cited statements/definitions read by this assembler; p.164 personally displayed. Deep Mochizuki proof is cited, not claimed re-proved.',
 ['turn459092419view2'],['1160–1215','1470–1523','2280–2349; complete remark and only opening of next section','2755–2770'])
]
putjson(AUDIT/(REV+'_sources.json'),{
 'recorded_at_utc':NOW,'who':MODEL,'exposure':'Source-guided published-source comparison; not blind.',
 'sources':extra_sources,
 'failed_web_opens':[{'url':'https://doi.org/10.1215/kjm/1250281022','outcome':'Web tool internal error; no metadata or statement inferred from this failed open.'}],
 'scope_limit':'No full mixed-prime configuration left exactness is credited as established or used.'})

verification_path = PAPER/(STEM+'_source_verification.json')
verification = json.loads(verification_path.read_text())
verification['date'] = NOW
verification['credit_revision'] = {'record':'audits/'+REV+'.md','known_transport':'Mochizuki2007 Theorem3.10 / published Theorem3.1; Saidi–Tamagawa2009 Theorem2.6.',
 'configuration_scope':'Direct relative single-prime cusp-kernel proof retained; full pro-p-prime configuration discrepancy is not resolved or used.',
 'prior_metadata_sha256':sha(BASE/(STEM+'_source_verification.json'))}
for s in verification['sources']:
    if s['key'] == 'SaidiTamagawa2009':
        s['opened_locators'] += '; credit revision: Definition2.1 pp158–159; Theorem2.6 p164 complete; Remark3.14 pp177–178 reread; reference [Mochizuki2] p185.'
        s['used_for'] += '; known cuspidally pro-r transport and precise configuration-scope discrepancy.'
        s['status'] += '; fresh assembler primary-source statement comparison recorded separately.'
        s['sha256'] = extra_sources[-1]['sha256']
        s['bytes'] = extra_sources[-1]['bytes']
        s['local_research_path'] = extra_sources[-1]['local_research_path']
        s['verification_record'] += '; audits/'+REV+'.md'
verification['sources'].extend(extra_sources[:3])
putjson(verification_path,verification)
locator_path = PAPER/(STEM+'_SOURCE_LOCATORS.tsv')
cols = ['key','url','opened_locators','used_for','status','sha256','bytes','representation_note','verification_record']
with locator_path.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols,delimiter='\t',lineterminator='\n',extrasaction='ignore')
    w.writeheader();w.writerows(verification['sources'])

crosswalk_path=PAPER/(STEM+'_CROSSWALK.tsv')
with crosswalk_path.open() as f:
    reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames;crosswalk=list(reader)
assert len(crosswalk)==20
for row in crosswalk:
    if row['paper_label']=='prop-charp-boundary':
        row['check'] += ' ; VOL-I-B-CHARP4-024 ; VOL-I-B-CHARP4-025'
        row['credit']='Known transport: Mochizuki2007 AMS-TeX Theorem3.10 / published Theorem3.1, explicitly Saidi–Tamagawa2009 Theorem2.6. Short explicit boundary-model verification in the relative-r quotient retained. Former two-conjugation transport proof removed; no new-transport claim.'
    elif row['paper_label']=='prop-charp-relative':
        row['check'] += ' ; VOL-I-B-CHARP4-024'
        row['credit'] += ' Credit revision states the exact Mochizuki/ST full-fibre discrepancy; the direct narrower proof is retained without a broad priority claim.'
with crosswalk_path.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(crosswalk)
spans_path=PAPER/(STEM+'_source_spans.json')
spans=json.loads(spans_path.read_text())
for row in spans:
    if row['statement']=='A.5':
        row['credit_revision_note']='Historical source-proof read remains recorded. Current Proposition4.4 retains only the short boundary-model verification and cites the established Mochizuki/ST transport theorem; no novelty or independent proof credit for transport.'
putjson(spans_path,spans)

visual_notes={
 1:'Abstract credit added; title, empty author line, abstract and opening groups remain clear.',
 2:'Main statements unchanged; precise Mochizuki/ST theorem credits and context start are readable.',
 3:'Full-fibre scope discrepancy, recent context and overview have clean line and page breaks.',
 4:'Overview continuation and Kummer lemma display/proof fit.',
 5:'Kummer/normalizer proofs and following section heading are readable.',
 6:'Relative configuration notation, free-fibre proof and proposition statement fit.',
 7:'Complete direct finite-quotient proof and specialization statement remain readable.',
 8:'Arithmetic-fibre proof and credited Proposition4.4 statement fit without collision.',
 9:'Short boundary-model proof, known-theorem application and next section fit.',
10:'Open-subgroup continuation and compactification argument display correctly.',
11:'Frobenius polynomials and boundary-count formulas remain within margins.',
20:'Both new Mochizuki bibliography entries, version links, correction-note link and final ST entry are clear.'
}
visual={'frozen_at_utc':NOW,'who':MODEL,'type':'Editorial all-page render comparison and personal inspection of every changed page.',
 'source_sha256':sha(source),'pdf_sha256':sha(pdf),'baseline_pdf_sha256':render['baseline_pdf_sha256'],
 'renderer':render['renderer'],'dpi':render['dpi'],'pages':render['pages'],
 'personally_displayed_current_pages':changed,'visually_identical_previously_personally_displayed_pages':same,
 'baseline_record':'audits/VOL_I_B_SECTIONS_charp04_visual_v1.md','baseline_record_sha256':prior_frozen['VOL_I_B_SECTIONS_charp04_visual_v1.md'],
 'outcome':'PASS: all 20 pages covered; all 12 changed final pages personally inspected; 8 unchanged pages carried forward by equal render SHA-256.',
 'proof_credit':False,'main_independent_gate':'OPEN'}
putjson(AUDIT/(VIS+'_manifest.json'),visual)
visual_table='\n'.join('|%d|%s|%s|%s|'%(p['page'],p['sha256'],'Identical to v1' if p['unchanged_from_v1'] else 'Personally displayed current page',
 visual_notes.get(p['page'],'Exact same PNG SHA-256 as the personally inspected v1 page; prior observation remains applicable.')) for p in render['pages'])
(AUDIT/(VIS+'.md')).write_text(f'''# Paper04 credit revision: visual verification v2

Frozen {NOW}. Reviewer: {MODEL}. No human checking.

The current PDF is {sha(pdf)}, 20 pages, {pdf.stat().st_size} bytes; source is {sha(source)}.
All 20 pages were rendered with {render['renderer']} at {render['dpi']} dpi and compared with the exact v1 baseline PDF {render['baseline_pdf_sha256']} using the same settings.

Pages 1–11 and 20 changed. The reviewer personally displayed and inspected every one of these 12 current pages. Pages 12–19 have exactly the same PNG SHA-256 as the previously personally inspected v1 pages; their complete visual review is carried forward by this identity, rather than claimed as a new display. No clipping, collisions, illegible formula, damaged glyph, or broken citation/bibliography layout was observed. No further visual revision was required.

|Page|Current PNG SHA-256|Evidence|Observation|
|---|---|---|---|
{visual_table}

Event VOL-I-B-CHARP4-028 is editorial only. This record is separate from mathematical source checking and does not close the independent finite-field proof gate. The v1 audit, page-hash manifest and events remain immutable.
''')

event_path=AUDIT/(REV+'_check_events.tsv')
events=[
 ('VOL-I-B-CHARP4-024','PAPER:04_charp:credit_sources','primary-source statement and scope comparison',
  'PASS: Mochizuki AMS-TeX Theorem3.10/published Theorem3.1 and ST Theorem2.6 match known transport; exact group definitions, full-fibre discrepancy and all 2014 comments read. No full-p-prime fibre theorem inferred.'),
 ('VOL-I-B-CHARP4-025','E:ANABELIAN_A1:A.5','exposed revision check: known transport and explicit boundary model',
  'PASS at revised printed scope: short root-gerbe/right-exact-inertia, Heisenberg/relative-injection and transverse-fibre argument; final transport is cited known theorem applied to identity. No novelty or independent-reproof credit for transport.'),
 ('VOL-I-B-CHARP4-025','E:ANABELIAN_A1_SUCCESSOR:A.5','exposed revision check: known transport and explicit boundary model',
  'PASS at revised printed scope: short root-gerbe/right-exact-inertia, Heisenberg/relative-injection and transverse-fibre argument; final transport is cited known theorem applied to identity. No novelty or independent-reproof credit for transport.'),
 ('VOL-I-B-CHARP4-026','PAPER:04_charp:credit_revision_read','exposed expert revision and newcomer-oriented opening reading',
  'PASS: complete revision diff, revised abstract/credit/context/overview/Proposition4.4/bibliography read; unchanged proofs byte-identified with previous complete reading. All main hypotheses and exact known-input boundary remain readable. No blind reconstruction claimed.'),
 ('VOL-I-B-CHARP4-027','PAPER:04_charp:credit_revision_build','editorial portable build',
  'PASS: 20 pages; zero overfull, underfull and unresolved references; source '+sha(source)+'; PDF '+sha(pdf)+'.'),
 ('VOL-I-B-CHARP4-028','PAPER:04_charp:visual_v2_credit','editorial all-page render comparison and personal changed-page inspection',
  'PASS: all 20 page hashes compared; pages1–11,20 changed and personally inspected; pages12–19 identical to personally inspected v1. No proof credit.')
]
with event_path.open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['event_id','statement_id','date','who','type','outcome','record'])
    for e,s,t,o in events:
        rec='audits/'+(VIS if e.endswith('028') else REV)+'.md'
        w.writerow([e,s,DATE,MODEL,t,o,rec])

unchanged_table='\n'.join('|%s|%s|%s|%s|'%(b['description'],'–'.join(map(str,b['old_lines'])),'–'.join(map(str,b['new_lines'])),b['sha256']) for b in unchanged)
changes_table='\n'.join('|%s|%s–%s|%s–%s|'%(h['operation'],h['old_first_line'],h['old_last_line'],h['new_first_line'],h['new_last_line']) for h in changes)
(AUDIT/(REV+'.md')).write_text(f'''# Paper04: additive credit and exposition revision

Frozen {NOW}. Model: {MODEL}. No human checking.

## Provenance and scope

This is an exposed, source-guided revision check. The assembler had already read the original source proofs and the entire earlier assembled manuscript. The parent supplied the specific prior-literature credit and scope issue. The assembler then opened and read the primary texts at the exact loci below and revised the manuscript. None of this work is represented as an independent statement-only reconstruction. The independent finite-field A1 gate remains OPEN.

The previous source/expert and visual records, including all previous event identifiers, remain unchanged. This additive record corrects the current credit: the transport conclusion is already Mochizuki's maximal cuspidally pro-r reconstruction theorem, restated by Saidi–Tamagawa. The earlier long direct transport argument and its historical readings are preserved in the old frozen state; they do not establish novelty.

## Exact states

Previous source: {sha(BASE/(STEM+'.tex'))}; 1,550 lines.
Revised source: {sha(source)}; {len(new_lines)} lines.
Previous PDF: {sha(BASE/(STEM+'.pdf'))}.
Revised PDF: {sha(pdf)}; 20 pages, {pdf.stat().st_size} bytes.

The exact textual change is preserved in {REV}.diff and its changed-line spans are tabulated below. Original source-proof spans remain historical provenance; their hashes have not been repurposed as independent checking.

## Primary-source reading

1. Mochizuki's June 2007 AMS-TeX author version: prime-set conventions, the configuration-group definition on p.11, Proposition1.8(ii) and its stated argument on pp.14–15, the complete diagonal decomposition paragraph on p.20 before Proposition1.12, the fibre discussion on p.63 before Proposition3.8, and the complete Theorem3.10 statement on pp.73–74. The theorem's p.74 was also personally displayed, confirming the prime-not-equal-to-characteristic condition and both compatibility clauses. The full deep proof of Theorem3.10 has not been re-audited or re-proved here.
2. The author LaTeX version: complete Theorem3.1 statement, pp.80–81, compared with the AMS-TeX statement. The published numbering is corroborated by Saidi–Tamagawa's citation proof on p.164; publication volume/year/pages are verified in their reference [Mochizuki2], p.185.
3. The entire February 2014 comments, items(1)–(4), pp.1–2. These concern quasi-point-theoretic reconstruction, a diagonal-cover codomain correction, a Kummer injection, and the cyclotomic-action assertion. They do not amend the configuration-fibre claims at issue.
4. Saidi–Tamagawa's published 2009 PDF: Definition2.1 and quotient conventions, pp.158–159; complete Theorem2.6 and its citation proof, p.164; complete Remark3.14, pp.177–178. Page164 was personally displayed as well as read in the primary extraction.

The companion source JSON records exact local primary PDF hashes, byte sizes, URLs, versions, text spans and this assembler's web-open references. The DOI landing-page attempt failed; no assertion is derived from that failed retrieval.

## Mathematical and credit decisions

- The cited transport theorem applies to proper hyperbolic curves over finite fields, one rational puncture on each side, a Frobenius-preserving proper-group isomorphism carrying the specified decomposition groups, and r invertible in the field. Here the proper-group isomorphism is the identity after choosing equal point-section representatives. Its whole arithmetic quotient is unchanged. Cuspidally inner ambiguity is geometric. These are precisely the needed hypotheses and output.
- The assertion is identified as known in the abstract, Section1, proof overview, Proposition4.4 statement and final application. The bibliography distinguishes author-version and published numbering, with explicit links.
- The literal configuration-group convention first takes the maximal pro-Sigma quotient and then the maximal cuspidally pro-Sigma-dagger quotient. For finite k and Sigma=p-prime, Sigma-dagger=Sigma, so that second quotient has no effect. Mochizuki's cited fibre statements and Saidi–Tamagawa's later explicit unresolved-left-exactness remark therefore cannot be distinguished merely by claiming a relative versus full prime-set quotient. The paper states the discrepancy without claiming to resolve it.
- No full mixed-prime configuration left exactness is used or credited as established. Proposition4.2's direct finite-quotient proof is unchanged; it proves the narrower relative quotient with a single-prime cusp kernel. No broad priority claim is made.
- The boundary-model derivation is shortened while retaining tame Kummer charts, right-exact boundary inertia, the pro-r Heisenberg witness together with the proved relative fibre injection, and the transverse multiplicity-one cusp comparison. Its proof does not infer full mixed-prime injection.
- The former two-conjugation derivation of transport is removed from the current exposition. The final conclusion is a short application of the cited known theorem. All point-recognition, support-field, Kummer-cover, covering-persistence, specialization and characteristic-zero proofs remain unchanged.

## Expert and newcomer-oriented current-state reading

The assembler read the complete revision diff, all revised opening and context paragraphs, the complete shortened Proposition4.4, and the new bibliography entries. The opening still defines the geometric quotient and unchanged arithmetic group before TheoremsA/B, states all field/curve hypotheses, distinguishes the known cuspidal transport from the relative finite-quotient proof, and explains the remaining separation argument in the overview. All changed pages were subsequently visually inspected.

The earlier complete source reading plus the complete diff reading covers the current manuscript. The following exact equalities certify the unmodified mathematical blocks; this record does not claim that the whole unchanged text was freshly reread line by line.

|Unchanged block|Previous lines|Current lines|SHA-256 of equal block|
|---|---|---|---|
{unchanged_table}

## Exact changed spans

|Operation|Previous lines|Current lines|
|---|---|---|
{changes_table}

## Build, visual evidence and remaining gates

The portable builder completed three passes with zero overfull boxes, zero underfull boxes, and no unresolved reference. Current source and PDF hashes agree with its report.

Every final PDF page was rendered at 120 dpi with {render['renderer']} and compared with v1. Pages1–11 and20 changed and were personally inspected. Pages12–19 are render-byte-identical to v1, whose every page was previously personally inspected. All20 pages therefore have exact visual coverage. The separate v2 visual record and manifest give all page hashes.

Parent ROOT103/104 and the parent reading/visual records cover the previous frozen beeeb.../c3ae... state. Parent review of this credit revision remains pending. The main independent A1 reconstruction remains OPEN. This record does not certify final release, alter global classifications, absorb unrelated constructions, or change paper03.

Events VOL-I-B-CHARP4-024–028 are additive. Source checking, exposed mathematical checking, current-state reading, compilation and visual inspection remain separately typed.
''')

status=f'''# Paper04 verification status

Snapshot: {NOW}. GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed. No human checking.

|Gate|Status|Evidence|
|---|---|---|
|Original proof-chain readings|PASS at named whole spans|Earlier charp, root, tripod and assembled expert records; immutable|
|Current source-guided expert reading|PASS by complete revision reading plus exact unchanged-block comparison|VOL-I-B-CHARP4-025/026; {REV}.md|
|Known-result credit and exact primary scope|PASS|VOL-I-B-CHARP4-024; Mochizuki2007 Theorem3.10 / published3.1; ST2009 Theorem2.6; full-fibre discrepancy explicit|
|Finite-field statement-only reconstruction|OPEN|No successful whole-theorem outcome assumed|
|Parent newcomer/argument and visual reading|PASS on previous frozen state under ROOT103/104; current credit revision pending|Parent-owned records|
|Portable build|PASS; 20 pages, zero overfull/underfull/unresolved|VOL-I-B-CHARP4-027; PDF {sha(pdf)}|
|Current all-page visual coverage|PASS|VOL-I-B-CHARP4-028; 12 changed pages personally inspected, 8 render-identical to v1|
|Global classification and filing|PARENT-OWNED|No global file or paper03 artifact modified|

The cuspidal transport is a cited known theorem. The full mixed-prime configuration-fibre discrepancy is not resolved or used. This is not a final-completion declaration; the main independent gate remains open.
'''
for suffix in ['CHECK_STATUS.md','VERIFICATION.md']:
    (PAPER/(STEM+'_'+suffix)).write_text(status)
build_md=PAPER/(STEM+'_BUILD.md')
build_text=build_md.read_text().split('\nRevision snapshot:')[0]
build_md.write_text(build_text.rstrip()+f'\n\nRevision snapshot: {NOW}. Credit revision source {sha(source)}; PDF {sha(pdf)}. The unchanged portable builder ran three passes. Its build report is the current authority for page count and warning counts.\n')
deposit=PAPER/(STEM+'_DEPOSIT.md')
d=deposit.read_text()
d=re.sub(r'\*\*Status:\*\*.*', '**Status:** Credit-revised, source-checked, cleanly built and visually verified at the exact current PDF; not final. Independent finite-field reconstruction and parent review of this credit revision remain open.',d,count=1)
d=d.replace('The relative configuration, cusp transport, cover comparison, point recognition and support-field/Kummer-cover proofs are complete.',
 'The relative configuration, explicit boundary model, cover comparison, point recognition and support-field/Kummer-cover arguments are written out. Cusp transport is the known Mochizuki2007 maximal cuspidally pro-r theorem, explicitly restated by Saïdi–Tamagawa2009; the precise full-configuration scope discrepancy is stated without being used.')
d=d.replace('|Credit|Section1.2 separates Saïdi–Tamagawa\'s almost injectivity and normalizer; known inputs named.|',
 '|Credit|Section1.2 explicitly credits Mochizuki\'s known cuspidally pro-r transport (ST Theorem2.6), almost injectivity and the normalizer; distinguishes the unresolved full-configuration scope issue.|')
deposit.write_text(d)

revision_manifest={'frozen_at_utc':NOW,'who':MODEL,'status':'credit_revision_checked_main_independent_gate_open',
 'previous_source_sha256':sha(BASE/(STEM+'.tex')),'current_source_sha256':sha(source),
 'previous_pdf_sha256':sha(BASE/(STEM+'.pdf')),'current_pdf_sha256':sha(pdf),
 'source_lines':len(new_lines),'pdf_pages':20,'pdf_bytes':pdf.stat().st_size,
 'changed_source_spans':changes,'unchanged_mathematical_blocks':unchanged,
 'prior_frozen_records_verified_unchanged':prior_frozen,
 'changed_visual_pages':changed,'unchanged_visual_pages':same,
 'main_independent_gate':'OPEN','parent_current_revision_review':'PENDING',
 'events':sorted(set(e[0] for e in events))}
putjson(AUDIT/(REV+'_manifest.json'),revision_manifest)
manifest_path=PAPER/(STEM+'_MANIFEST.json')
manifest=json.loads(manifest_path.read_text())
manifest.update({'date':NOW,'status':'credit_revision_expert_build_visual_pass_independent_finite_field_gate_open',
 'source_sha256':sha(source),'pdf_sha256':sha(pdf),'pages':20,
 'independent_reconstruction':'OPEN; no successful whole finite-field theorem reconstruction assumed',
 'known_transport_credit':'Mochizuki2007 AMS-TeX Theorem3.10 / published Theorem3.1; Saidi–Tamagawa2009 Theorem2.6',
 'credit_revision_record':'audits/'+REV+'.md','credit_revision_record_sha256':sha(AUDIT/(REV+'.md')),
 'visual':'PASS: all20 pages covered; pages1–11,20 personally inspected; pages12–19 exact render matches to v1',
 'visual_record':'audits/'+VIS+'.md','visual_record_sha256':sha(AUDIT/(VIS+'.md')),
 'visual_manifest_sha256':sha(AUDIT/(VIS+'_manifest.json')),
 'parent_reading':'ROOT103/104 passed prior frozen state; parent current-credit-revision review pending.'})
for item in manifest['files']:
    p=PAPER/item['name'];item.update({'sha256':sha(p),'bytes':p.stat().st_size})
putjson(manifest_path,manifest)
freeze={'frozen_at_utc':NOW,'who':MODEL,'files':[],'main_independent_gate':'OPEN'}
for name in [REV+'.md',REV+'.diff',REV+'_sources.json',REV+'_manifest.json',
             REV+'_check_events.tsv',VIS+'.md',VIS+'_manifest.json']:
    p=AUDIT/name;freeze['files'].append({'path':str(p.relative_to(WORK)),'sha256':sha(p),'bytes':p.stat().st_size})
freeze['paper_source_sha256']=sha(source)
freeze['paper_pdf_sha256']=sha(pdf)
freeze['paper_manifest_sha256']=sha(manifest_path)
putjson(AUDIT/(REV+'_freeze.json'),freeze)
print(json.dumps(freeze,indent=2))
print('Freeze SHA-256:',sha(AUDIT/(REV+'_freeze.json')))

