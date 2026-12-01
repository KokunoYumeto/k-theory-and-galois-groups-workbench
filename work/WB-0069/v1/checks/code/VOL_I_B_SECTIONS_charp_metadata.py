#!/usr/bin/env python3
"""Record paper04's exact assembly scope without closing independent gates."""
from pathlib import Path
import csv,difflib,hashlib,json,re
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[2]
WORK=ROOT/"VOL_I_B_SECTIONS_work";OUT=WORK/"papers/04_charp";AUD=WORK/"audits"
STEM="VOL_I_B_SECTIONS_04_charp"
NOW=datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00","Z")
WHO="GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed; paper04 assembler"
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
texpath=OUT/(STEM+".tex");tex=texpath.read_text();source_hash=sha(texpath)
build=json.loads((OUT/(STEM+"_build_report.json")).read_text())
assert build["source_sha256"]==source_hash
assert build["maximum_overfull_pt"]==0 and not build["unresolved_references"]
classification=list(csv.DictReader((AUD/"VOL_I_B_SECTIONS_charp_classification.tsv").open(),delimiter="\t"))
ids={r["item_id"] for r in classification}
old_by={}
for e in csv.DictReader((AUD/"VOL_I_B_SECTIONS_charp_check_events.tsv").open(),delimiter="\t"):
 old_by.setdefault(e["statement_id"],[]).append(e["event_id"])
def base(n):return "E:ANABELIAN_A1:"+n
def suc(n):return "E:ANABELIAN_A1_SUCCESSOR:"+n
rows=[
("thm-charp-finite",[base("A.1"),suc("A.1")],"Main finite-field theorem, every finite constant extension, full proper geometric prime-to-p group and whole arithmetic group. Independent reconstruction remains separate."),
("thm-charp-fg",[base("A.33"),suc("A.33")],"Positive-characteristic branch, all hyperbolic curves over finitely generated fields. Characteristic-zero branch is separately printed."),
("lem-charp-kummer",[base("A.30"),suc("A.30")],"Known Kummer and Lang–Néron inputs with the complete rational-point group argument, including characteristic zero; no finite-generation assertion for K×."),
("lem-charp-point-kummer",[suc("B.68"),base("A.19")],"Restricted implication: equal point-section classes give zero Kummer classes for a map to a semiabelian variety. The broader nonreduced-modulus/full-abelianization assertion of B.68 is not subsumed."),
("lem-charp-normalizer",[base("A.17"),suc("A.17")],"Known Saïdi–Tamagawa2009 Lemma1.7, applied to a section projecting onto the whole arithmetic group; not new."),
("lem-charp-free",[base("A.2"),suc("A.2")],"Complete Frattini, Magnus-centre, action-extension and finite-quotient domination proof."),
("prop-charp-relative",[base("A.3"),suc("A.3")],"Full single-prime cusp relative exactness, finite A×A normal core; no full mixed-prime fibre injection."),
("prop-charp-arithmetic",[base("A.4"),suc("A.4")],"Pointed-curve lift, tame proper-pair specialization and whole-G_k arithmetic comparison."),
("prop-charp-boundary",[base("A.5"),suc("A.5")],"Root-gerbe boundary, Heisenberg inertia, transverse cusp comparison and two-conjugation transport."),
("lem-charp-open",[base("A.14"),suc("A.14")],"Same-prime open-subgroup lemma, arbitrary index; duplicated opening removed but both finite cores preserved."),
("prop-charp-compactification",[base("A.15"),suc("A.15")],"Expanded successor proof at Σ⊂p′ only. The version allowing p∈Σ remains separate."),
("prop-charp-recognition",[base("A.18"),suc("A.49")],"Pure recognition at Σ⊂p′ using all covers, before point labels are identified. No exceptional-finiteness premise."),
("prop-charp-orientation",[suc("A.42"),base("A.19")],"Finite-level primitive orientation and integral difference cocycle; P≠Q now explicit, exactly as used in separation."),
("lem-charp-evaluation",[suc("A.43"),base("A.19")],"Individual-residue-field evaluation via self-normalization and a central coboundary."),
("lem-charp-support",[base("A.21"),suc("A.21")],"Elementary difference-fibre bound and odd-primary subgroup fixing p-primary torsion. Broader successor prime-set consequences remain separate."),
("prop-charp-field-criterion",[base("A.20"),suc("A.20")],"Support-field Kummer-cover/Weil contradiction at printed prime-to-p scope; exact n handles r dividing n."),
("prop-charp-criterion",[base("A.19"),suc("A.19")],"Full prime-to-p cuspidal criterion from recognition, Kummer and the elementary support field."),
("prop-charp-covering",[base("A.31"),suc("A.31")],"All-constant-extension pointed-cover equivalence, Hilbert90 uniqueness, descent and compatible full paths. No primitive-cover supply result is absorbed."),
("prop-charp-specialization",[base("A.32"),suc("A.32")],"Full proper finite-field-to-finitely-generated reduction, including arithmetic surjectivity. SGA1 XIII2.10 is a section."),
("cor-charp-characteristic-zero",[base("A.33"),suc("A.33")],"Characteristic-zero branch with the full geometric profinite group, over fields finitely generated over Q; ordinary all-prime Kummer/Abel consequence.")
]
for _,ri,_ in rows:
 for item in ri:assert item in ids,item
printed=re.findall(r"\\begin\{(?:maintheorem|lemma|proposition|corollary)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}",tex)
assert set(printed)=={r[0] for r in rows}
def tsv(path,fields,data):
 with path.open("w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter="\t");w.writeheader();w.writerows(data)
cross=[];events=[]
for n,(label,ri,credit) in enumerate(rows,1):
 eid=f"VOL-I-B-CHARP4-{n:03d}"
 checks=list(dict.fromkeys([eid]+[v for i in ri for v in old_by.get(i,[])]))
 cross.append(dict(paper="04_charp",paper_label=label,ledger_ids=" ; ".join(ri),
                   check=" ; ".join(checks),stacks="none",credit=credit))
 for item in ri:
  events.append(dict(event_id=eid,statement_id=item,date="2026-11-30",who=WHO,
    type="targeted whole assembled-proof check",
    outcome="PASS at printed scope. Complete statement/proof and dependencies read. Source-guided, not independent. "+credit,
    record="audits/VOL_I_B_SECTIONS_charp04_source_expert_audit.md"))
events.extend([
 dict(event_id="VOL-I-B-CHARP4-021",statement_id="PAPER:04_charp:expert_read",date="2026-11-30",who=WHO,type="whole-manuscript expert reading",
 outcome="PASS at source SHA-256 "+source_hash+". Complete opening, every proof and bibliography read; exact source spans recorded. Exposed/source-guided, not a blind reconstruction.",
 record="audits/VOL_I_B_SECTIONS_charp04_source_expert_audit.md"),
 dict(event_id="VOL-I-B-CHARP4-022",statement_id="PAPER:04_charp:build",date="2026-11-30",who=WHO,type="editorial build",
 outcome=f"PASS: {build['pages']} pages, zero overfull/underfull/unresolved. Build is not a proof check or visual-page inspection.",
 record="papers/04_charp/"+STEM+"_build_report.json")])
tsv(OUT/(STEM+"_CROSSWALK.tsv"),["paper","paper_label","ledger_ids","check","stacks","credit"],cross)
tsv(AUD/"VOL_I_B_SECTIONS_charp04_check_events.tsv",["event_id","statement_id","date","who","type","outcome","record"],events)

scope=[
("Grothendieck","https://grothendieck.umontpellier.fr/149.pdf","Cote149 scans35–36; scan35 manuscript page17; both complete transcriptions","Historical pointed-cover question; p-primary interpretation","Assembler and earlier current-run auditors read both; no ambiguous historical word is quoted","VOL_I_B_SECTIONS_source/his_text/149/149_scan035.tex","charp_audit; assembler"),
("SGA1","https://arxiv.org/abs/math/0206203v2","III7.3/7.4 p70 (PDF86); X3.8/3.9 p217 (PDF233); XIII2.9–2.12 pp288–291 (PDF304–307); XIII5.2/5.3 pp315–316 (PDF331–332)","Curve lifting, proper-pair specialization, inertia and tame Kummer charts","Opened and matched at these exact locators in the current-run primary-source audit","VOL_I_B_SECTIONS_tmp/tangent_sources/SGA1.pdf","tripod_charp_targeted_check §§1–2,6"),
("Bellingeri2004","https://arxiv.org/pdf/math/0110129v2","§2.1, complete Fadell–Neuwirth discussion","Discrete surface-fibre exact sequence","Author machine-readable source and primary PDF opened in current run; cited portion matched","VOL_I_B_SECTIONS_retrieved/tripod/Bellingeri_2004.pdf","charp_audit; tripod_charp_targeted_check §6"),
("SaidiTamagawa2009","https://www.kurims.kyoto-u.ac.jp/~prims/pdf/45-1/45-1-5.pdf","Lemma1.7 p144 whole proof; Cor1.11(iii) pp147–148; Remark3.14 pp177–178 whole remark; arXivv2 calls it Remark3.13","Known section normalizer and exact almost-injectivity history","Published PDF and arXiv text opened in current run; no re-audit of deep almost-injectivity proof","","charp_priority_record; tripod_charp_targeted_check"),
("Milne2013","https://www.jmilne.org/math/CourseNotes/LEC.pdf","v2.21: Prop14.2 p90; Theorem14.9/Remark14.10 pp96–97; Theorem24.1(a) p144; adjacent local-class discussion","Curve cohomology, tower comparison and primitive point orientation","Primary web PDF opened and matched in current run; local retrieval HTTP406, no local copy asserted","","tripod_charp_targeted_check §6"),
("MilneJacobian","https://www.jmilne.org/math/xnotes/JVs.pdf","12June2021 revision: §8 p28 (PDF index27), modulus/divisor paragraph; Prop9.1 p30 (PDF index29)","Reduced generalized-Jacobian divisor description; connected r-power abelian covers","Primary web PDF opened and exact portions read by assembler30Nov2026; local retrieval HTTP406","","assembler; web turn673365997view0/1"),
("Milne2020","https://www.jmilne.org/math/CourseNotes/ANT.pdf","v3.08,19July2020: Theorem5.1 p85 and following unit/torsion paragraph","Number-field unit theorem in all-prime Kummer argument","Exact primary local PDF/text theorem read by assembler30Nov2026","VOL_I_B_SECTIONS_tmp/tangent_sources/milneANT.pdf","assembler"),
("Conrad2006","https://math.stanford.edu/~conrad/BSDseminar/refs/Kktrace.pdf","22Feb2006 author version: regular-extension conventions, Theorem2.1 p3 and Example2.4 p4","Lang–Néron modulo trace and number-field application","Primary PDF/text downloaded and exact portions read by assembler; theorem separately checked in current run","VOL_I_B_SECTIONS_tmp/charp_primary/Conrad.pdf","tripod_charp_targeted_check; assembler"),
("Deligne1974","https://www.numdam.org/item/10.1007/BF02684373.pdf","Formula(1.5.1), Theorem(1.6), Frobenius convention, pp275–276","Integral Frobenius polynomial, trace and Weil bound","Primary scan opened and precise statements matched in current run; not a re-audit of Deligne's whole proof","VOL_I_B_SECTIONS_retrieved/tripod/Deligne_1974_Weil_I.pdf","tripod_charp_targeted_check §6"),
("HoshiSawadaTsujimura2024","https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS1984.pdf","IntroductionB/C; Def1.3; Lemmas1.8–1.12; Thm1.13/Cor1.14 pp11–14","Relative prime-to-p fibre over FULL tame base; context comparison","Primary PDF opened; no promotion to completed-proper-base fibre theorem","VOL_I_B_SECTIONS_retrieved/tripod/RIMS1984.pdf","tripod_charp_targeted_check §6"),
("HoshiTsujimura2026","https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS2007.pdf","Abstract, IntroductionA(i), referring to Thm1.8/Remark1.8.1","Full-étale affine Artin–Schreier point injectivity; context comparison","Primary statement-level scope comparison; neither proper nor geometrically prime-to-p conclusion inferred","VOL_I_B_SECTIONS_retrieved/tripod/RIMS2007.pdf","tripod_charp_targeted_check §6")]
sources=[]
for key,url,loc,use,status,path,record in scope:
 p=ROOT/path if path else None
 sources.append(dict(key=key,url=url,opened_locators=loc,used_for=use,status=status,
  sha256=sha(p) if p and p.is_file() else "",bytes=p.stat().st_size if p and p.is_file() else "",
  representation_note="Research copies remain outside the deliverable tree.",verification_record=record,local_research_path=path))
fields=["key","url","opened_locators","used_for","status","sha256","bytes","representation_note","verification_record"]
tsv(OUT/(STEM+"_SOURCE_LOCATORS.tsv"),fields,[{k:r[k] for k in fields} for r in sources])
(OUT/(STEM+"_source_verification.json")).write_text(json.dumps(dict(date=NOW,who=WHO,sources=sources),indent=2,ensure_ascii=False)+"\n")

baseline=ROOT/"VOL_I_B_SECTIONS_tmp/charp_primary/paper04_first_clean.tex"
before=baseline.read_text().splitlines();after=tex.splitlines()
diff="\n".join(difflib.unified_diff(before,after,fromfile="first_clean_source",tofile="expert_checked_source",lineterm=""))+"\n"
(AUD/"VOL_I_B_SECTIONS_charp04_source_revision.diff").write_text(diff)
changes=[dict(operation=t,old_lines=[a+1,b],new_lines=[c+1,d]) for t,a,b,c,d in
 difflib.SequenceMatcher(a=before,b=after,autojunk=False).get_opcodes() if t!="equal"]
(AUD/"VOL_I_B_SECTIONS_charp04_source_revision.json").write_text(json.dumps(dict(
 baseline_sha256=sha(baseline),source_sha256=source_hash,changed_spans=changes),indent=2)+"\n")
spans=json.loads((OUT/(STEM+"_source_spans.json")).read_text())
table="\n".join(f"|{r['source']}|{r['statement']}|{r['first_line']}–{r['last_line']}|{r['proof_body_sha256']}|" for r in spans)
audit=f"""# Paper04 source and expert audit

Snapshot: {NOW}. Auditor: {WHO}. No human review. This is exposed source-guided assembly and a complete expert proof check, not an independent reproof.

## Outcome and precise reading

**PASS at the printed mathematical scope. Separate independent-reconstruction and final editorial gates remain open.** Source SHA-256: {source_hash}. PDF SHA-256: {build['pdf_sha256']}. The PDF has {build['pages']} pages and zero overfull, underfull or unresolved-reference warnings.

The initial assembled text was read consecutively in complete spans1–260,261–520,521–780,781–1040,1041–1300,1301–1524, including every proof and bibliography entry. All subsequent mathematical and editorial changes were read in the complete source diff and in their revised context. The overview's integral identity was also read after correction. Exact final changed spans and hashes appear in VOL_I_B_SECTIONS_charp04_source_revision.json, with the full companion diff. The parent reported an additional whole newcomer/argument reading of the initial1,524-line manuscript; its final-diff sign-off is a separate parent-owned event.

## Mathematical checks

1. The geometric quotient alone is prime-to-p; G_K is whole throughout. The finite-field theorem includes every finite extension. The finitely generated theorem includes all hyperbolic compactification types and imperfect fields.
2. Free-fibre injection uses the Frattini automorphism kernel, the fully proved Magnus-centre calculation, and compactness to dominate finite quotients. No split discrete extension is assumed.
3. The configuration proof labels all punctures on a finite A-cover. Monodromy is trivial on boundary and compact homology, hence has r-group image. The core over A×A preserves a normal r-subgroup even if r divides |A|. No full mixed-prime fibre injection is claimed.
4. Lifting and specialization concern smooth proper pairs and a transverse fibre of multiplicity one. The arithmetic comparison is an isomorphism on geometric kernels and the identity on the whole G_k.
5. The boundary right-exact sequence follows from tame root charts and descent. The explicit Heisenberg commutator detects infinite r-inertia, the fibre injection preserves it, and two conjugations make transport lie over the identity proper group.
6. The open-subgroup lemma uses two finite cores without an index hypothesis. Compactification recovers the full pro-r group, its Frobenius action and the boundary residue degrees at every open level.
7. Point recognition uses finite intersections of section neighbourhoods and two compactness arguments. It does not presume surjective transitions on rational points or known labels.
8. P≠Q is now explicit in the orientation statement. Its primitive degree-one class at every finite r-power coefficient forces inertia multiplier one. The crossed homomorphism has residues(1,−1); its integral identity never divides by n.
9. Arithmetic Frobenius is specified on Hom(T_rJ,Z_r(1)). Self-normalization moves a comparison conjugator into central inertia, so the difference cocycle evaluates to zero over each individual residue field.
10. Nonzero Jacobian difference fibres have at most two pairs; the proof handles a shared base point, uniqueness of the degree-two pencil and inseparability in characteristic two. An odd-primary subgroup fixes p-primary torsion and every pair, giving one proper support field.
11. Exactness of the divisor-class order n rules out a geometric rth root even when r divides n. The constants tower has finite intersection with the support field, so the exceptional count is bounded and the displayed Weil inequality is impossible. No Boxall or exceptional-finiteness theorem is a premise.
12. The pointed-cover equivalence preserves full prime-to-p topology. Hilbert90 uniqueness specifies a(u)=u∘a⁻¹; the invariant divisor degree is −p^e and cannot be divisible by the free deck order. Characteristic covers, unique descent and norms give one fixed full path.
13. Proper specialization uses a smooth model with disjoint sections and arithmetic surjectivity from a normal henselian domain. Affine genus zero uses a multiplicative coordinate. Affine genus one uses a prime-to-p multiplication cover and a reduced generalized Jacobian; its torus has no geometric p-primary torsion, so the exact function degree contradicts the boundary zero count.
14. The characteristic-zero branch is separate and uses the full geometric profinite group. Its all-prime Kummer/Abel proof has Lang–Néron, Mordell–Weil and the number-field unit theorem at their proper scopes.

## Corrections made in the assembled reading

- Added P≠Q in the two-residue statement; the main proof already used only this case.
- Removed division by n from the overview.
- Made Π_C^Σ uniform and defined the arithmetic cusp quotient and root stack.
- Restricted expanded successor compactification/recognition to Σ⊂p′.
- Removed the duplicated statement at the start of the open-subgroup proof while preserving its full argument.
- Used only the direct necessary inclusion in the Kummer intersection before its explicit converse, avoiding an unnecessary inverse-limit assertion.
- Added exact primary Jacobian, unit theorem and Conrad locators, and explicit arithmetic Frobenius.
- Added ordinary theorem-type names in prose references, the Hilbert90 action convention, and the initial distinct-points contradiction hypothesis in the affine proof.

## Whole source statements and proofs

The following are full statement-plus-proof spans, not claims to have read entire large monolithic source files. Original source and independent-reconstruction files remain unchanged.

|Source|Statement|Whole lines|Proof-body SHA-256|
|---|---|---|---|
{table}

Contextual base-source reading spans were1–408,950–1325,1320–1375,1580–1805; successor spans were1015–1200,1290–1420,2610–2766,3249–3345,12447–12580. Incidental neighbouring text in these spans is not a certificate of the neighbouring theorems. The optional finite-exception route was read for comparison, but the paper uses the elementary support-field route.

## Source provenance

The SOURCE_LOCATORS and source_verification records distinguish current-run source-auditor openings from additional assembler openings. Complete audit records were read before reusing their verified references. Milne's generalized-Jacobian modulus description is §8, printedp28/PDFindex27; Proposition9.1 on connected abelian covers is separately printedp30/PDFindex29. Conrad Theorem2.1 and Example2.4 and Milne ANT Theorem5.1 were read in primary local texts. The Milne Jacobian and étale-cohomology PDFs were opened on the primary web source; direct local requests returned HTTP406 and no local copy is invented.

SGA1 XIII2.10 is a section. Recomposed printed and original marginal page numbers are distinguished. Hoshi–Sawada–Tsujimura2024 has the full tame base; Hoshi–Tsujimura2026 has the full-étale affine Artin–Schreier hypotheses. Neither is promoted beyond those scopes.

## Classification and remaining gates

The crosswalk has exactly{len(rows)} rows, one per printed statement, with canonical ledger IDs verified against the existing classification. No global classification was changed. The p∈Σ successor extension, arbitrary-prime-set criteria, the full nonreduced-modulus/abelianization B.68 statement, and distinct primitive-cover or small-cover witness constructions remain separate at unprinted scopes. There is no blanket subsumption of a source return.

The finite-field statement-only independent reconstruction remains open at this snapshot, and prior unsuccessful attempts remain immutable. Final parent changed-text/newcomer sign-off, all-page visual verification of the final PDF, global metadata and filing are separate gates. This audit does not claim them complete.
"""
(AUD/"VOL_I_B_SECTIONS_charp04_source_expert_audit.md").write_text(audit)
status=f"""# Paper04 verification status

Snapshot: {NOW}. GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed. No human checking.

|Gate|Status|Evidence|
|---|---|---|
|Original proof-chain readings|PASS at named whole spans|Charp, root, tripod and assembled expert records|
|Assembled expert reading|PASS|VOL-I-B-CHARP4-021; source {source_hash}|
|Finite-field statement-only reconstruction|OPEN|Separate worker; no successful outcome assumed|
|Parent newcomer/argument reading|Initial whole reading reported; final diff review pending|Parent-owned event to follow|
|Primary sources|PASS at cited portions|SOURCE_LOCATORS and source_verification|
|Portable build|PASS, {build['pages']} pages; zero overfull/underfull/unresolved|PDF {build['pdf_sha256']}|
|All-page personal visual check|OPEN|Separate visual record required|
|Global classification and filing|PARENT-OWNED|No global file modified|

This is not a final-completion declaration. Earlier failed or conditional reconstruction records remain preserved.
"""
for suffix in ("_CHECK_STATUS.md","_VERIFICATION.md"):(OUT/(STEM+suffix)).write_text(status)
(OUT/(STEM+"_BUILD.md")).write_text(f"""# Building paper04

Run python {STEM}_build.py with TeX Live, pdfLaTeX, Latin Modern, AMS packages, natbib, geometry, microtype, hyperref, enumitem and booktabs installed.

The builder runs three passes and reports unresolved references, overfull boxes, source/PDF hashes and page count. It uses no network. If a prebuilt format or font map is absent, it creates temporary ones from installed files without changing system configuration.

The current build has {build['pages']} pages and zero overfull, underfull or unresolved-reference warnings. Building is an editorial check, not a proof check.
""")
(OUT/(STEM+"_DEPOSIT.md")).write_text("""# Deposit sheet — paper04

**Title:** Prime-to-characteristic point separation, after Grothendieck

**Authors:**

**Series:** The Galois theory of the tower, II: sections and points.

**Status:** Assembled, source-checked and cleanly built; not final. Independent finite-field reconstruction and final editorial gates remain open.

**Subject:** Arithmetic fundamental groups; point sections; positive-characteristic anabelian geometry; cuspidalization.

**Keywords:** prime-to-p fundamental group; rational point; section injectivity; configuration space; generalized Jacobian; Kummer theory; finite field; Weil bound.

## Abstract

Grothendieck asked whether characteristic-primary divisor differences persisting through every pointed prime-to-characteristic cover force equality. This paper proves point-section injectivity for proper hyperbolic curves over finite fields in the maximal geometric prime-to-characteristic quotient, keeping the whole arithmetic Galois group, after every finite extension of constants. It extends to all hyperbolic curves over fields finitely generated in positive characteristic. The relative configuration, cusp transport, cover comparison, point recognition and support-field/Kummer-cover proofs are complete. The paper identifies the pointed-cover condition with collision and states the characteristic-zero consequence for the full geometric fundamental group. Mathematics and text are AI-produced and source-checked by GPT-6 Astra (OpenAI), ChatGPT Pro mode, effort not exposed,30November2026; no human has checked them.

## Eight opening components

|Component|Location|
|---|---|
|Title|Point separation and Grothendieck's covering idea are named.|
|Abstract|Historical question first; theorem, implications and AI/checking disclosure explicit.|
|Full main statements|Section1 TheoremsA/B, all field, curve, quotient and finite-extension hypotheses.|
|Consequence|Section1 explains point separation and the pointed-cover question.|
|Credit|Section1.2 separates Saïdi–Tamagawa's almost injectivity and normalizer; known inputs named.|
|Recent context|Section1.2 compares Hoshi–Sawada–Tsujimura2024 and Hoshi–Tsujimura2026 precisely.|
|Scope|Section1 and final section distinguish injectivity, existence, smaller prime sets and cover supply.|
|Overview|Section2 explains finite cores, the boundary, point counts, support field, Kummer cover and affine reductions.|

## Rights and filing

The text and programs are dedicated to the public domain under CC0 1.0. Workbench: https://github.com/KokunoYumeto/k-theory-and-galois-groups-workbench . Record: https://github.com/KokunoYumeto/mathematics-workbenches . No registry number, filing commit or Hexagon identifier has been assigned or invented.
""")

bib=r"""@article{Bellingeri2004,author={Bellingeri, P.},
 title={On presentations of surface braid groups},journal={Journal of Algebra},
 volume={274},number={2},pages={543--563},year={2004},doi={10.1016/j.jalgebra.2003.12.009}}
@misc{Conrad2006,author={Conrad, B.},title={Chow's K/k-image and K/k-trace, and the Lang--Neron theorem},
 year={2006},note={Author version, 22 February 2006},url={https://math.stanford.edu/~conrad/BSDseminar/refs/Kktrace.pdf}}
@article{Deligne1974,author={Deligne, P.},title={La conjecture de Weil. I},
 journal={Publications mathematiques de l'IHES},volume={43},pages={273--307},year={1974},doi={10.1007/BF02684373}}
@misc{Grothendieck,author={Grothendieck, A.},title={La longue marche a travers la theorie de Galois},
 year={1981},note={Unpublished manuscript, cote149, scans35--36},url={https://grothendieck.umontpellier.fr/149.pdf}}
@book{SGA1,author={Grothendieck, A. and Raynaud, M.},title={Revetements etales et groupe fondamental (SGA1)},
 series={Documents mathematiques},volume={3},publisher={Societe Mathematique de France},year={2003},
 note={Recomposed edition of the 1971 text},eprint={math/0206203v2},archivePrefix={arXiv}}
@misc{HoshiSawadaTsujimura2024,author={Hoshi, Y. and Sawada, K. and Tsujimura, S.},
 title={The anabelian geometry of configuration spaces of hyperbolic curves in positive characteristic},
 year={2024},note={RIMS preprint1984},url={https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS1984.pdf}}
@misc{HoshiTsujimura2026,author={Hoshi, Y. and Tsujimura, S.},
 title={On anabelian geometry in positive characteristic via Artin--Schreier Galois evaluation},
 year={2026},note={RIMS preprint2007},url={https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS2007.pdf}}
@misc{Milne2013,author={Milne, J. S.},title={Lectures on etale cohomology},
 year={2013},note={Version2.21},url={https://www.jmilne.org/math/CourseNotes/LEC.pdf}}
@misc{Milne2020,author={Milne, J. S.},title={Algebraic number theory},
 year={2020},note={Version3.08},url={https://www.jmilne.org/math/CourseNotes/ANT.pdf}}
@misc{MilneJacobian,author={Milne, J. S.},title={Jacobian varieties},year={2021},
 note={Author revision12June2021 of the 1986 Arithmetic Geometry chapter, pp167--212},url={https://www.jmilne.org/math/xnotes/JVs.pdf}}
@article{SaidiTamagawa2009,author={Saidi, M. and Tamagawa, A.},
 title={A prime-to-p version of Grothendieck's anabelian conjecture for hyperbolic curves over finite fields of characteristic p>0},
 journal={Publications of the Research Institute for Mathematical Sciences},
 volume={45},number={1},pages={135--186},year={2009},doi={10.2977/PRIMS/1234361157}}
"""
(OUT/(STEM+"_references.bib")).write_text(bib)
manifest=dict(paper="04_charp",title="Prime-to-characteristic point separation, after Grothendieck",authors=[],
 date=NOW,status="assembled_checked_build_pass_separate_gates_open",source_sha256=source_hash,
 pdf_sha256=build["pdf_sha256"],pages=build["pages"],printed_statements=len(rows),
 independent_reconstruction="open; no successful event assumed",visual="open",
 model="GPT-6 Astra (OpenAI)",mode="ChatGPT Pro",effort="not exposed",human_check=False,
 files=[dict(name=p.name,sha256=sha(p),bytes=p.stat().st_size) for p in sorted(OUT.iterdir())
 if p.is_file() and p.suffix not in {".aux",".log",".out"} and not p.name.endswith("_MANIFEST.json")])
(OUT/(STEM+"_MANIFEST.json")).write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+"\n")
print(json.dumps(dict(time=NOW,source_sha256=source_hash,pdf_sha256=build["pdf_sha256"],
 crosswalk_rows=len(cross),event_rows=len(events),source_spans=len(spans),
 audit_sha256=sha(AUD/"VOL_I_B_SECTIONS_charp04_source_expert_audit.md")),indent=2))
