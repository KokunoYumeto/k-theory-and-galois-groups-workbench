#!/usr/bin/env python3
"""Bind the manually completed paper-four gates to their exact final artifacts.

This records the root's completed readings and page inspection. It does not
generate or infer a proof check from a build, a hash, or an earlier success log.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re

O = Path(__file__).resolve().parents[1]
D = O / 'papers/04_charp'
A = O / 'audits'
S = 'VOL_I_B_SECTIONS_04_charp'
NOW = datetime.now(timezone.utc).isoformat()
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed; 30 November 2026'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def read_tsv(p):
    with p.open(newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def write_tsv(p, rows):
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t')
        w.writeheader()
        w.writerows(rows)

report = json.loads((D / (S + '_build_report.json')).read_text())
assert report['source_sha256'] == '4fb3d64f1f87a070a539fe165e34effdef9176c42c32ebbf68af316ec38dee57'
assert report['pdf_sha256'] == '8b9467981b3709538ff1cb467aebb8ff21477e46299f064e71f2e028cf8ff03d'
assert report['pages'] == 20 and report['maximum_overfull_pt'] == 0
assert report['underfull_boxes'] == 0 and not report['unresolved_references']
for suffix, key in [('.tex', 'source_sha256'), ('.pdf', 'pdf_sha256')]:
    assert sha(D / (S + suffix)) == report[key]
visual = json.loads((A / 'VOL_I_B_SECTIONS_charp04_final_render_comparison.json').read_text())
assert visual['pdf_sha256'] == report['pdf_sha256']
assert len(visual['pages']) == 20 and visual['changed_pages'] == [19]
for row in visual['pages']:
    p = O.parent / row['path']
    assert sha(p) == row['sha256']
assert (A / 'VOL_I_B_SECTIONS_root_charp_main_reconstruction_review.md').is_file()

visual_record = f'''# Final paper04 page inspection

{NOW}; {WHO}; root reviewer. Editorial inspection, not a mathematical proof check.

The root personally displayed and read final page19 after the method-note revision. It is legible, with no clipping, overlap, broken reference or misplaced equation. All other19 pages have exactly the same PNG hashes as the credit revision previously personally inspected by the root, directly or by verified image identity with its earlier all20-page inspection. The comparison was made at120dpi using pdftoppm26.05.0 and is recorded for every page in `VOL_I_B_SECTIONS_charp04_final_render_comparison.json`.

Final PDF SHA-256: {report['pdf_sha256']}. Final source SHA-256: {report['source_sha256']}. The final change is confined to the method paragraph: it reports the separately reconstructed main theorems, their independently proved auxiliary scaffolding and the preserved unsuccessful attempts. The root read that complete paragraph in source and on the rendered page. All mathematical statements and proofs, citations and bibliography entries are unchanged from the fully read credit revision. The build has20pages, zero overfull boxes, zero underfull boxes and no unresolved references. The earlier root expert/newcomer readings and complete credit-revision review therefore cover the complete final text, with this final paragraph supplied by direct reading.
'''
(A / 'VOL_I_B_SECTIONS_root_charp04_final_visual.md').write_text(visual_record)
events = [dict(event_id='VOL-I-B-ROOT-113', statement_id='E:ANABELIAN_A1:A.1',
    date=NOW, who=WHO+'; root reviewer', type='editorial personal all-page visual inspection',
    outcome='PASS: final page19 personally viewed and complete final method paragraph read; other19 rendered pages independently hash-identical to previously root-viewed credit revision;20pages with zero overfull/underfull/unresolved issues.',
    record='audits/VOL_I_B_SECTIONS_root_charp04_final_visual.md')]
write_tsv(A / 'VOL_I_B_SECTIONS_charp04_final_check_events.tsv', events)

cross = read_tsv(D / (S + '_CROSSWALK.tsv'))
extra = {
 'thm-charp-finite': ['VOL-I-B-BMAIN-001', 'VOL-I-B-ROOT-111', 'VOL-I-B-ROOT-109', 'VOL-I-B-ROOT-113'],
 'thm-charp-fg': ['VOL-I-B-BMAIN-002', 'VOL-I-B-ROOT-112'],
 'prop-charp-relative': ['VOL-I-B-BRCR-001'],
 'prop-charp-arithmetic': ['VOL-I-B-BRCR-002'],
 'prop-charp-boundary': ['VOL-I-B-BRCR-003'],
 'prop-charp-criterion': ['VOL-I-B-BCC-001', 'VOL-I-B-ROOT-108'],
}
for row in cross:
    check = [x.strip() for x in row['check'].split(';') if x.strip()]
    row['check'] = ' ; '.join(dict.fromkeys(check + extra.get(row['paper_label'], [])))
    if row['paper_label'] == 'thm-charp-finite':
        row['credit'] = row['credit'].replace('Independent reconstruction remains separate.', 'Separate same-model scaffolded reconstruction completed; original manuscript proof was not supplied.')
write_tsv(D / (S + '_CROSSWALK.tsv'), cross)
canonical = {x.strip() for r in cross for x in r['ledger_ids'].split(';') if x.strip()}
sources = read_tsv(D / (S + '_SOURCE_LOCATORS.tsv'))
tex = (D / (S + '.tex')).read_text()
bib_count = len(re.findall(r'^\\bibitem', tex, re.M))

verification = f'''# Verification record for paper4

**Completed:** {NOW}. {WHO}. This paper is complete at its explicit crosswalk scope. The broader series remains in progress. No human, independent-model-family or formal proof-assistant verification is claimed.

## Printed mathematics and whole readings

The paper has20statement environments linked to{len(canonical)}canonical result IDs. The original chain, every consolidated proof and every stated dependency have complete exposed readings, with their precise spans and source identities in the charp, targeted tripod, assembled expert and root records. The root read the whole initial1,524-line assembled source, then every mathematical revision; it also read all20rendered pages as a newcomer. The assembler performed a separate whole expert reading. The complete later credit revision and its unchanged proof blocks were read and checked, and the root directly viewed all12changed pages while independently verifying the other8page hashes.

The final revision changes only the method paragraph, which the root read completely in source and on final page19. The other19page images are identical to the fully covered credit revision. Thus the entire final text has both mathematical/reader coverage and final visual coverage; neither a page count nor a successful compilation is being substituted for reading.

The proof preserves the full arithmetic group, proves only the required relative single-prime cusp exactness, compares every represented cover and its compactification, recognizes point sections through finite intersections, proves primitive orientation without dividing an integral cocycle, and constructs a proper support field from bounded Jacobian difference fibres. A Kummer-cover/Weil-bound contradiction separates the points. The pointed-cover equivalence includes uniqueness, descent and compatible full paths. The finitely generated reduction treats disjoint specialization, imperfect fields and both affine genus cases. The characteristic-zero corollary uses the full geometric group and all-prime Kummer injectivity.

## Separate statement-first reconstruction

| Result | Frozen reconstruction | Exact qualification |
|---|---|---|
|Relative configuration R and marked transport T|07:08:02UTC; `VOL_I_B_SECTIONS_blind_relative_cr_derivation.md`|Formal auxiliary statements only; no project proof supplied. Whole root review passed.|
|Marked cuspidal criterion C|07:38:04UTC; `VOL_I_B_SECTIONS_blind_cuspidal_criterion_derivation.md`|Own ordinary-H1, duality, proper-cover isolation, finite-exception and constants-compatible Chebotarev route; root whole review passed. Unmarked strengthening remains proposed.|
|Main A, including every finite constant extension|07:53:32UTC; `VOL_I_B_SECTIONS_blind_main_reconstruction_derivation.md`|Reconstructed from its statement and the worker's independently proved T/C, with R upstream. Scaffolded, not an unhinted first encounter.|
|Main B, all hyperbolic curves over finitely generated positive-characteristic fields|Same07:53:32freeze|Proper henselian specialization induction plus explicit cyclic/Heisenberg covers and simultaneous point lifting. No original manuscript proof supplied.|
|Characteristic-zero corollary|Earlier fresh partial charp reconstruction|Successful all-prime Kummer proof; its then-conditional positive-characteristic part was not counted as a finite-field proof.|

The root read every auxiliary derivation and the complete main addendum, its26chronology events and source catalog. ROOT111/112 bind the successful main check to the frozen bytes; their exact review is `VOL_I_B_SECTIONS_root_charp_main_reconstruction_review.md`. The auxiliary statements and parent messages are disclosed. Earlier unsuccessful, partial and search-exposed attempts remain unchanged and retain their actual outcomes. All separate workers used the same model.

## Known results, source matching and scope

The paper has{bib_count}bibliography entries and{len(sources)}exact source/version rows. Every relied-on source was opened and matched at its stated locator. Machine-readable versions were used where obtained; the source register discloses PDF-only, scan and failed alternate retrieval cases. Exact external files are not redistributed. The separate reconstructed proofs have their own complete source catalogs, including the Stacks tags for henselian finite-etale equivalence, specialization, universal-homeomorphism invariance, compactification and tame Riemann-Hurwitz.

Marked cuspidal transport is credited as known: Mochizuki2007 AMS-TeX Theorem3.10, published numbering Theorem3.1, and Saidi–Tamagawa2009 Theorem2.6. The paper retains a short explicit boundary-model verification. The broader full mixed-prime configuration-fibre discrepancy between the cited passages remains explicitly unresolved and is not used. The direct narrower relative proof remains valid on its own. Saidi–Tamagawa's normalizer and almost-injectivity history, Grothendieck's pointed-cover question, SGA1, Lang–Neron, generalized Jacobians and the Weil bound retain their exact credit.

The printed support-field proof and the separate finite-exception reconstruction prove the same criterion by different routes. The latter is retained as complete verification material, not promoted to an unmarked or stronger theorem. The main statements assert injectivity; they do not construct points from arbitrary sections. Smaller prime sets and optimized finite separation witnesses remain separate questions. Broader source clauses not printed here retain their own inventory status.

## Build and final pages

Three pdfLaTeX passes completed with {report['engine']}. The final PDF has20pages and{report['pdf_bytes']:,}bytes. Overfull boxes:0; maximum0pt; underfull boxes:0; unresolved references:0. Every final page has direct inspection coverage or equal-image transfer from a personally viewed page, with every changed page personally viewed. The final comparison and root page verdict are separate audit artifacts.

| Artifact | SHA-256 |
|---|---|
|TeX|{report['source_sha256']}|
|PDF|{report['pdf_sha256']}|

## Availability and filing

The authors line is blank. The paper states AI production, exact available effort information, date, no human checking and CC0 1.0 dedication. The standalone source and portable builder need no attached draft or network access. Format1 workbench records preserve full statements, events, exact sources and proof checks. Registry numbers, filing commits and Hexagon identifiers remain unassigned. Completion is not a claim of external filing. No unchanged attached file, fetched paper, scan, extracted source or page rendering is returned.
'''
(D / (S + '_VERIFICATION.md')).write_text(verification)
(D / (S + '_CHECK_STATUS.md')).write_text(f'''# Completed paper4 gates

Completed at{NOW}, at the exact20-row crosswalk scope.

- Complete printed-proof and dependency readings, expert and newcomer whole readings:PASS.
- Separate same-model R/T/C and scaffolded main A/B reconstructions:PASS, with exposure and unsuccessful attempts preserved.
- Known transport credit and precise primary-source matching:PASS; broader full-fibre discrepancy explicitly not used.
- Final method paragraph and all20PDF pages:PASS; page19 personally viewed, other19equal to inspected images.
- Build:20pages, zero overfull/underfull/unresolved issues.

No mathematical gate remains within the printed scope. Existence of points from arbitrary sections, smaller prime sets and external filing are not claimed.
''')
(D / (S + '_BUILD.md')).write_text(f'''# Building paper4

Run `python {S}_build.py` from this directory. TeX Live with pdfLaTeX, Latin Modern, AMS packages, natbib, geometry, microtype, hyperref, enumitem and booktabs is required. The standalone source uses an inline bibliography and no project-relative inputs.

The builder runs three passes, reports exact source/PDF hashes, page count and warning counts, and fails on an overfull box above2pt or an unresolved reference. It uses no network. If the installation lacks a prebuilt format or font map, the program creates temporary ones from installed files without changing system configuration.

Final checked build:20pages, zero overfull boxes, zero underfull boxes, no unresolved references. Source SHA-256 {report['source_sha256']}; PDF SHA-256 {report['pdf_sha256']}. Rebuilding may change PDF metadata. The supplied PDF bytes are those covered by the final visual inspection.

The main proof is mathematical; it does not depend on a numerical certificate. Earlier finite examples and diagnostic computations remain precisely scoped in the separate audits and are not premises of the two main theorems. A successful build is an editorial check, not a proof check.
''')
dp = D / (S + '_DEPOSIT.md')
dt = dp.read_text()
dt = re.sub(r'\*\*Status:\*\*[^\n]*', '**Status:** Complete and ready for filing at the exact crosswalk scope. All main reconstructions, printed-proof/dependency checks, whole readings, source matching and final visual/build checks have passed. No external filing or identifier assignment has occurred.', dt)
dt += f'\n## Final verification identity\n\nCompleted{NOW};20pages,20statement environments,{len(canonical)}canonical result IDs,{bib_count}bibliography entries and{len(sources)}source/version rows. Separate same-model reconstruction is explicitly scaffolded by independently reconstructed auxiliary statements. Earlier failed and exposed attempts remain in the records. Final source `{report["source_sha256"]}`; final PDF `{report["pdf_sha256"]}`.\n'
dp.write_text(dt)

patterns = ['VOL_I_B_SECTIONS_charp04*', 'VOL_I_B_SECTIONS_root_charp*',
 'VOL_I_B_SECTIONS_blind_relative_cr*', 'VOL_I_B_SECTIONS_blind_cuspidal_criterion*',
 'VOL_I_B_SECTIONS_blind_main_reconstruction*', 'VOL_I_B_SECTIONS_root_cuspidal_criterion_review.md',
 'VOL_I_B_SECTIONS_blind_charp*', 'VOL_I_B_SECTIONS_tripod_charp*', 'VOL_I_B_SECTIONS_charp_priority*']
paths = [p for p in D.iterdir() if p.is_file() and p.suffix not in {'.aux','.log','.out'} and p.name != S+'_MANIFEST.json']
for pattern in patterns:
    paths.extend(A.glob(pattern))
paths.append(Path(__file__).resolve())
artifacts = [dict(path=str(p.relative_to(O)), bytes=p.stat().st_size, sha256=sha(p))
    for p in sorted(set(paths)) if p.is_file()]
manifest = dict(paper='04_charp', title='Prime-to-characteristic point separation, after Grothendieck',
    authors=[], frozen_utc=NOW, paper_status='complete at explicit crosswalk scope',
    source_sha256=report['source_sha256'], pdf_sha256=report['pdf_sha256'],
    paper_pages=20, printed_statement_environments=20, canonical_result_ids=len(canonical),
    bibliography_entries=bib_count, source_version_records=len(sources),
    all_pages_visually_inspected=True, overfull_boxes=0, underfull_boxes=0, unresolved_references=0,
    main_theorem_statement_first_reconstructions=2,
    independent_reconstruction_qualification='same-model; scaffolded by independently reconstructed R/T/C; no original manuscript proof supplied; all chronology retained',
    model='GPT-6 Astra (OpenAI)', mode='ChatGPT Pro', effort='not exposed', human_check=False,
    foreign_sources_included=False, external_filing=False, artifacts=artifacts)
(D / (S + '_MANIFEST.json')).write_text(json.dumps(manifest, indent=2)+'\n')
print(json.dumps({k:v for k,v in manifest.items() if k!='artifacts'}, indent=2))
