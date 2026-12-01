#!/usr/bin/env python3
"""Write the paper's original metadata, without copying cited source documents.

Run from any directory after the source-check workspace is present. The source
register hashes exactly the files read; those third-party files are excluded from
the deliverable. This script does not claim to perform mathematical verification.
"""
from pathlib import Path
import csv, hashlib, json, re

WORK = Path(__file__).resolve().parents[1]
ROOT = WORK.parent
OUT = WORK / 'papers/02_tangents'
STEM = 'VOL_I_B_SECTIONS_02_tangents'
DATE = '2026-11-30'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed'

def digest(path):
    p = ROOT / path
    b = p.read_bytes()
    return hashlib.sha256(b).hexdigest(), len(b)

def tsv(path, rows, fields):
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fields, delimiter='\t')
        w.writeheader(); w.writerows(rows)

sources = []
def src(key, url, version, path, locators, used, scope):
    sha, size = digest(path)
    sources.append(dict(citation_key=key, url=url, version=version,
        sha256=sha, bytes=size, locators=locators, used_for=used,
        verification_status='verified cited statement', proof_scope=scope,
        checked_date=DATE, source_file_excluded=path))

src('cdt', 'https://arxiv.org/src/2109.09040v4', 'arXiv 2109.09040v4; published JAMS 38(3), 2025',
    'external_charp/cdt/VUDC.tex',
    'Section 1, equation (1.0.2), TeX label Legendre, source lines 309–324.',
    'Lambda normalization lambda=16q+O(q^2), q=exp(pi i tau), and the level-two tripod uniformization.',
    'Actual v4 TeX opened and exact displayed formula read. No use or verification of the unbounded-denominators theorem.')
src('deligne', 'https://publications.ias.edu/sites/default/files/61_LeGroupeFondamentalDroite.pdf', 'Published 1989, MSRI Publications 16, 79–297',
    'VOL_I_B_SECTIONS_tmp/tangent_sources/deligne1989.pdf',
    'Section 15.19, printed p.239; Sections 15.23–15.26, printed pp.241–242; 15.26 explicitly returns to the relative tame setting.',
    'Relative tangential specialization; tame formal-coordinate comparison; dependence only on first-order tangent data.',
    'Exact primary passages and short proofs read. Relative tameness hypotheses matched; not a new construction of this paper.')
src('filom', 'https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1031.pdf', 'JTNB 30(2), 2018, 409–429; DOI 10.5802/jtnb.1031',
    'VOL_I_B_SECTIONS_tmp/f46_sources/filom_belyi.pdf',
    'Section 2, discussion before Proposition 2.4, p.414; Theorem 3.1 and complete proof, pp.415–417.',
    'Comparison with Belyi pairs generating the function field; classical rational commensurator method.',
    'Theorem and complete proof read. The paper independently writes the needed commensurator calculation and does not impose Filom\'s field-generation hypothesis.')
src('grothendieck', 'https://grothendieck.umontpellier.fr/149.pdf', 'Undated cote 149; supplied diplomatic transcript',
    'VOL_I_B_SECTIONS_source/his_text/149/149_scan085.tex',
    'Scan 85, manuscript p.42; relative setup scans 79–84; specialization context scans 85–95.',
    'Historical distinction between ordinary geometric splittings and their completed Kummer packet.',
    'Supplied original-page transcription read and contextual scans checked. Ambiguous editorial wedge is not treated as an established formula; no quotation reproduced. This hash identifies the transcript, not the archive PDF.')
src('sgaone', 'https://arxiv.org/pdf/math/0206203v2', 'SGA1 LNM224,1971; recomposed arXiv math/0206203v2',
    'VOL_I_B_SECTIONS_tmp/tangent_sources/SGA1.pdf',
    'XIII Corollaire 2.12: original pp.392–394, reedition pp.290–292; Proposition 4.1: original pp.415–416, reedition pp.306–307; second Example 4.4: original p.420, reedition p.309; Proposition 4.6: original pp.421–422, reedition pp.310–311, PDF pp.326–327; Propositions 5.2/5.5 and Corollaires 5.3/5.6: original pp.428–433, reedition pp.315–318.',
    'Geometric curve presentation; right-exact relative homotopy; characteristic-zero product theorem; local and relative tame Kummer covers.',
    'Primary French statements and proofs of 4.1, 4.4, 4.6 and 5.2–5.6 read, with attached translation. Presentation statement matched. Underlying cohomological purity and properness theorems are carried established inputs. No left injection inferred from 4.1.')
src('sgaone_translation', 'https://arxiv.org/abs/math/0206203v2', 'Supplied English reading edition; reference is to SGA1 itself',
    'VOL_I_B_SECTIONS_source/latex_sources/SGA1_EN/01_SGA1_EN_COMPLETE_PUBLISHED_SCOPE_READER.tex',
    'Exposé XIII, Corollary 2.12; Sections 4–5, including complete local and relative Abhyankar discussions.',
    'Machine-readable check against the French reedition.',
    'Supplied text read at cited units; no translation copied into the deliverable.')
src('gjrw', 'https://arxiv.org/src/alg-geom/9410031v1', 'arXiv alg-geom/9410031v1; Journal of Algebra183,1996,420–455',
    'external_charp/gjrw/main.tex',
    'Proposition 6.1, TeX label normal-over, source lines 1552–1589; preprint p.24.',
    'Finite generation of Picard groups of normal schemes over absolutely finitely generated fields.',
    'Actual TeX entire proposition and proof read; primary PDF also checked by coordinator. Roquette\'s finiteness theorem inside its proof is carried background.')
src('gjrw_pdf', 'https://arxiv.org/pdf/alg-geom/9410031v1', 'arXiv v1 primary PDF',
    'VOL_I_B_SECTIONS_tmp/tangent_sources/GJRW.pdf',
    'Proposition 6.1 and proof, p.24.', 'Version and pagination match for gjrw.',
    'Entire statement and proof read by coordinator; compared with source by manuscript worker.')
src('hmn', 'https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS1995.pdf', 'RIMS Preprint1995, June2026',
    'external_charp/hoshi_tangent/source.pdf',
    'Propositions 1–4 and Remark 1; five-page text plus cover.',
    'Current comparison: log-geometric tangential morphisms, homotopy, composition and first-order conormal basis.',
    'Entire primary article read. It constructs tangential morphisms from geometric input; no ordinary-Kummer recognition criterion was found in the article.')
src('jannsen', 'https://epub.uni-regensburg.de/26684/1/jannsen12.pdf', 'Mathematische Annalen280,1988,207–245; DOI10.1007/BF01456052',
    'VOL_I_B_SECTIONS_tmp/tangent_sources/jannsen1988.pdf',
    'Equation (3.1), p.216; Theorem (3.2), pp.216–217; Kummer sequence (3.27) and Lemma (3.26), p.222.',
    'Continuous cohomology of inverse systems and the derived-limit comparison.',
    'Exact definitions and statements read. General derived-functor comparison is carried; the paper proves the full-power Kummer limits and bounded-torsion Mittag–Leffler step explicitly.')
src('milneant', 'https://www.jmilne.org/math/CourseNotes/ANT.pdf', 'Version3.08, 19July2020',
    'VOL_I_B_SECTIONS_tmp/tangent_sources/milneANT.pdf',
    'Theorem4.4 and short proof, pp.70–71; Theorem5.1 and unit-structure discussion, p.85.',
    'Finite ideal class group and Dirichlet unit theorem.',
    'Exact statements and the short class-number deduction read. Minkowski and Dirichlet theorems are standard carried inputs, not newly re-proved.')
src('mochizuki', 'https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Local%20Pro-p%20Anabelian%20Geometry%20of%20Curves.pdf', 'Author version of Inventiones138,1999,319–423',
    'VOL_I_B_SECTIONS_tmp/f46_sources/mochizuki_hom.pdf',
    'TheoremsA/B, author pp.3–4; Theorem16.5 and following full-profinite remark,p.86; Theorem17.1,p.87.',
    'Full profinite open Hom theorem for hyperbolic curves and marked regular function-field reconstruction.',
    'All cited statements, surrounding full-profinite formulation and geometric-inner conventions read and matched. Deep proofs not independently re-proved.')
src('mochizuki_comments', 'https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Local%20Pro-p%20Anabelian%20Geometry%20of%20Curves%20(comments).pdf', 'June2019 author corrections',
    'VOL_I_B_SECTIONS_tmp/f46_sources/mochizuki_hom_comments.pdf',
    'Complete one-page document, items1–2.',
    'Check whether the cited Hom statements are affected by listed corrections.',
    'Entire correction document read; its two local textual corrections do not alter the cited statements.')
src('scherrzieve', 'https://arxiv.org/src/1310.2555', 'arXiv1310.2555; published MRL21(6),2014,1389–1406',
    'external_charp/scherr_zieve/main.tex',
    'Theorem1.1, TeX label mochizuki, source lines125–139; construction in the proof.',
    'Belyi map over the given number field sending a prescribed finite geometric set to the boundary.',
    'Actual TeX theorem and construction opened; exact arbitrary finite-set/Galois-conjugacy hypothesis matched. This known theorem is not claimed as a new result.')
src('stix', 'https://www.math.uni-frankfurt.de/~stix/research/preprints/STIXcuspsec20120802homepage.pdf', 'Author version dated24February2012, notwithstanding later filename',
    'VOL_I_B_SECTIONS_tmp/tangent_sources/stix2012.pdf',
    'Proposition11 and Lemma14,p.7; Proposition16, Theorem17 and Remark18,pp.8–9; Theorem30,Corollaries31–32,pp.11–12.',
    'Kummer cusp packet, inertia and normalizer facts, packet injectivity and intrinsic peripheral recognition.',
    'Exact statements and their short proofs read. Finitely generated characteristic-zero non-divisibility/non-Tate hypotheses matched. Numbering is not mixed with arXivv1; general proper point injectivity is an established input.')
src('stix_source_context', 'https://arxiv.org/src/0809.0017', 'arXiv0809.0017v1; earlier numbering',
    'external_charp/stix/main.tex',
    'Earlier Proposition8/Theorem14 and associated local theory; comparison only.',
    'Machine-readable earlier source cross-check; not the numbering cited in the manuscript.',
    'Source read in audit. The2012 primary PDF controls all numbered citations in paper2.')
src('stacks_algebra', 'https://stacks.math.columbia.edu/tag/031T', 'Supplied Stacks commit a04446e; current official tag matched',
    'VOL_I_B_SECTIONS_source/stacks/source/algebra.tex',
    'Tag031T, Lemma10.157.6(2), label lemma-normal-domain-intersection-localizations-height-1; source lines44060ff.',
    'Normal noetherian domain as intersection of its height-one localizations.',
    'Entire statement and proof read in attached source; coordinator also matched official tag. Standard result cited, not recast as new.')
src('stacks_kummer', 'https://stacks.math.columbia.edu/tag/03PL', 'Supplied Stacks commit a04446e',
    'VOL_I_B_SECTIONS_source/stacks/source/etale-cohomology.tex',
    'Tag03PL, Lemma59.28.1; source lines2841–2887.',
    'Finite étale Kummer exact sequence when n is invertible.',
    'Entire exact sequence and root-cover proof read. Fixed-prime mixed-characteristic scope retained only where that prime is invertible.')
src('stacks_curves', 'https://stacks.math.columbia.edu/tag/0C1D', 'Supplied Stacks commit a04446e',
    'VOL_I_B_SECTIONS_source/stacks/source/curves.tex',
    'Tag0C1D, label lemma-rh; source lines2388ff.',
    'Riemann–Hurwitz for smooth proper curves, used to derive the punctured Euler-characteristic formula.',
    'Exact statement and proof reference read; characteristic-zero separability and geometric constant fields checked.')
src('wickelgren', 'https://sites.math.duke.edu/~kgw/papers/Kyoto.pdf', 'Author version revised3February2012',
    'VOL_I_B_SECTIONS_tmp/tangent_sources/wickelgren2012.pdf',
    'Sections3.3–3.5, Corollary3.12 and Lemma3.16.',
    'Comparison with nilpotent section obstructions and known rational tangential Kummer coordinates.',
    'Cited sections/statements read. No verification claim for every nilpotent obstruction theorem in the article.')
src('wickelgren_source', 'https://arxiv.org/src/1107.1790v1', 'arXiv1107.1790v1,11June2011',
    'external_charp/wickelgren/nNilpi1Obs_6_11_11.tex',
    'Labels kappadefn,tgtl_pts_0_Gm,kabratlbasepoints,pmkpi1restcor.',
    'Machine-readable source for corresponding Kummer-coordinate discussion.',
    'Actual source opened; manuscript numbered references are to the2012 author PDF.')

tsv(OUT/(STEM+'_SOURCE_LOCATORS.tsv'), sources, list(sources[0]))
(OUT/(STEM+'_source_verification.json')).write_text(json.dumps({
    'date':DATE,'who':WHO,'records':sources,
    'notes':['Cited sources are excluded from deliverables.',
             'verified cited statement means the exact cited scope was read, not independent reproof of every background theorem.',
             'No absolute priority claim follows from a bounded literature search.']},indent=2,ensure_ascii=False)+'\n')

L='E:LM6_POINTS_AS_SECTIONS:st:'
K='E:K17:'
rows=[]
def row(label, ids, events, credit, stacks='none'):
    rows.append(dict(paper='02_tangents',paper_label=label,ledger_ids=' ; '.join(ids),
       check=' ; '.join(events),stacks=stacks,credit=credit))
C=lambda n:'VOL-I-B-CHARP-'+str(n).zfill(3)
row('thm-tangents-twohom',[L+'F.45'],[C(26),C(40),'TRIPOD-038'],
    'Two-map recognition from Mochizuki A/16.5, Scherr–Zieve1.1, Stix2012 Prop11/16 and Thm17. Includes prescribed unique image and finite-extension descent.')
row('thm-tangents-finite',[L+'F.46'],[C(27),C(41),'VOL-I-B-FERMAT-036'],
    'Finite-étale restriction; classical lambda normalization CDT(1.0.2), rational commensurator compared with Filom3.1. Exact Q equality and general16mu(K) containment only; unequal degrees required.')
row('thm-tangents-unmarked',[K+'prop:archive-unmarked-curve'],[C(38),'TRIPOD-037'],
    'Full relative product-diagram counterexample. SGA1 XIII4.6 supplies Künneth; base group is allowed to move. No assertion with base fixed pointwise.')
row('prop-tangents-packet',[L+'F.17',L+'A.14'],[C(20),C(56)],
    'Known: Stix2012 Prop11/Lemma14, Prop16, Thm17/Remark18, Thm30/Cor31–32. Finitely generated characteristic-zero scope; no new cusp-packet theorem.')
row('lem-tangents-kummer',[L+'F.17',L+'F.46',K+'F149-FULLINJ'],[C(20),C(27),C(30)],
    'Ordinary Kummer injection and full-completion torsion calculation; Stacks031T and Milne5.1 are known inputs. Infinite-rank free divisor group retained.')
row('lem-tangents-localmap',[L+'F.45',L+'F.23'],[C(26)],
    'Local leading coefficient formula proved directly from root towers; Deligne15.18–26 supplies known tangential functor and normal/conormal convention.')
row('prop-tangents-bare',[L+'F.18',K+'prop:archive-bare-extension'],[C(21),C(37)],
    'Merged cocycle-translation observation; isolated extension only. Full-curve recognition is separate.')
row('ex-tangents-two',[L+'F.45'],[C(40)],
    'Explicit degree-four Belyi witness for tangent2, newly reimplemented and checked exactly.')
row('lem-tangents-injective',[L+'F.46'],[C(27),'VOL-I-B-FERMAT-036'],
    'Euler-characteristic deduction from SGA1 XIII2.12 and Stacks0C1D; open Hom injectivity equivalent to finite étaleness in stated affine hyperbolic scope.')
row('lem-tangents-coefficients',[L+'F.46'],[C(27),'VOL-I-B-FERMAT-036'],
    'Local coefficient identity from lambda16 and rational commensurator. Full argument printed; classical method credited to Filom3.1 and CDT(1.0.2).')
row('lem-tangents-limits',[K+'F149-KUM'],[C(28)],
    'Known finite Kummer exact sequence Stacks03PL and Jannsen(3.1)/(3.27); full-power inverse-limit and bounded-Picard-torsion refinements proved here.')
row('lem-tangents-frames',[K+'F149-TORSOR',K+'F149-SPLIT',K+'F149-FULLINJ',L+'F.17'],[C(20),C(29),C(30),C(32)],
    'Cocycle torsor and ordinary unit image consolidated; distinguish cocycles from conjugacy classes and units from their completion.')
row('ex-tangents-oneprime',[K+'F149-UNIT'],[C(31)],
    'Explicit one-prime Kummer class on Spec Z[1/ell]; no all-prime étale assertion where primes are noninvertible.')
row('thm-tangents-relative',[K+'thm:archive-relative',K+'F149-CHERN-LOCAL',L+'F.17'],[C(20),C(33),C(34),C(57)],
    'Relative normalizer comparison under explicit injective homotopy sequence; Deligne15.19/15.26 and SGA1 XIII4.1/4.4/5.2–5.6. Root-cover Chern orientation; splitting equivalence under Pic finitely generated.')
row('cor-tangents-arithmeticbase',[L+'F.17',K+'F149-SPLIT'],[C(20),C(29)],
    'GJRW Prop6.1 supplies Picard finite generation for normal finite-type Q bases; no new finiteness theorem.')
row('thm-tangents-generic',[K+'thm:archive-generic'],[C(35)],
    'Generic-to-global ordinary tangent criterion; finite Kummer, all-prime valuation divisibility and Stacks031T; no Picard finiteness assumption.')
row('prop-tangents-marked',[K+'prop:archive-marked-recognition'],[C(36),C(58)],
    'Known Mochizuki field/curve Hom reconstruction plus generic extension. Identified number-field marking and regular extension required; realizable diagrams only.')
row('cor-tangents-no-unmarking',[K+'cor:archive-no-unmarking'],[C(39),'TRIPOD-037'],
    'Immediate formal consequence of marked preservation and actual unmarked-diagram automorphism; no broader reconstruction impossibility.')
row('prop-tangents-unitdefect',[L+'F.19'],[C(22)],
    'Exact local unit defect; class-group finiteness and Dirichlet from Milne4.4/5.1. Ordinary local valuations require integral and almost-all-zero values.')
row('ex-tangents-unitdirections',[L+'F.20'],[C(23)],
    'Counterexample to exhaustion by powers of one fixed unit; biquadratic norm computation; corrected complete formula is preceding proposition.')
row('prop-tangents-connectedcomponent',[L+'F.20'],[C(23)],
    'Correct idele identity-component assertion with prescribed real signs; net of ordinary units and connected archimedean subgroup.')
row('prop-tangents-ideles',[L+'F.21'],[C(24)],
    'Rational completed-idele decomposition and exact gluing obstruction; isomorphism of abelian groups, sign fixed, finite support modulo every n.')
row('ex-tangents-idelicfailures',[L+'F.22'],[C(25)],
    'Infinite-support local family and omitted-real-sign ambiguity; refutes stronger unconditional gluing, retains precise corrected statement.')
row('prop-tangents-specialization',[L+'F.23'],[],
    'Leading-coefficient specialization for a smooth proper marked trait and its change under uniformizer rescaling; Deligne15.26 and SGA1 XIII4–5. The full proof is printed.')

text=(OUT/(STEM+'.tex')).read_text()
labels=[]
pattern=r'\\begin\{(?:maintheorem|theorem|proposition|lemma|corollary|example|definition|remark)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}'
labels=re.findall(pattern,text)
assert len(labels)==len(set(labels))==len(rows),(len(labels),len(rows))
assert set(labels)=={r['paper_label'] for r in rows}
new_events=[]
for number,r in enumerate(rows,59):
    event=C(number)
    existing=r['check'].split(' ; ') if r['check'] else []
    r['check']=' ; '.join(existing+[event])
    new_events.append(dict(event_id=event,statement_id=r['ledger_ids'].split(' ; ')[0],
        date=DATE,who=WHO+'; paper2 manuscript worker of this run',
        type='used and rechecked in this run',
        outcome='Whole printed statement and proof checked in '+r['paper_label']+
                '; no substantive fault found at the explicit hypotheses. '+r['credit']+
                ' This is a source-exposed manuscript check, not a new statement-first reconstruction.',
        record='papers/02_tangents/'+STEM+'_VERIFICATION.md'))
event_fields=['event_id','statement_id','date','who','type','outcome','record']
tsv(OUT/(STEM+'_CHECK_EVENTS.tsv'),new_events,event_fields)
fragment=WORK/'audits/VOL_I_B_SECTIONS_charp_check_events.tsv'
with fragment.open() as f: old_events=list(csv.DictReader(f,delimiter='\t'))
old_by_id={r['event_id']:r for r in old_events}
for e in new_events:
    if e['event_id'] in old_by_id:
        assert old_by_id[e['event_id']]==e, 'Do not silently overwrite an earlier check event.'
    else:old_events.append(e)
tsv(fragment,old_events,event_fields)
for r in rows:
    r['check']+=' ; VOL-I-B-ROOT-054'
tsv(OUT/(STEM+'_CROSSWALK.tsv'),rows,['paper','paper_label','ledger_ids','check','stacks','credit'])
tsv(OUT/(STEM+'_label_map.tsv'),[{k:r[k] for k in ['paper_label','ledger_ids','credit']} for r in rows],['paper_label','ledger_ids','credit'])
print(json.dumps({'source_records':len(sources),'statement_environments':len(rows),
    'current_manuscript_checks':len(new_events),'directory':str(OUT)},indent=2))
